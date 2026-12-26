"""The four tools the LLM can call. Code does all the arithmetic."""

from collections import Counter
from datetime import date

from . import lichess
from .stats import compare

BREAK_DAYS = 14
SESSION_MINUTES = 30
SPEEDS = ["ultraBullet", "bullet", "blitz", "rapid", "classical"]
WHY = {"type": "string", "description": "One short sentence: why you are making this call."}
PLAYER = {
    "username": {"type": "string", "description": "Lichess username, such as thibault."},
    "speed": {"type": "string", "enum": SPEEDS, "description": "Time control to study."},
}
DATES = {
    "from_date": {"type": "string", "description": "Optional first day, as YYYY-MM-DD."},
    "to_date": {"type": "string", "description": "Optional last day, as YYYY-MM-DD."},
}
# Every tool returns these fields, so every description ends with this.
SCORING = (
    " How to read the scores: a win counts 1, a draw 0.5 and a loss 0. expected_pct is the average "
    "Elo expected score, 1 / (1 + 10^((opponent - player) / 400)): 50% against an equal player, "
    "36% against one rated 100 points higher. gap is the actual score minus the expected score, in "
    "percentage points. gap_needed is how large the gap must be before luck is an unlikely "
    "explanation (a z-test at the 5% level, stricter when several groups are compared)."
)


def _schema(name, description, required, optional=None):
    required = {"why": WHY, **required}
    return {
        "name": name,
        "description": description + SCORING,
        "input_schema": {
            "type": "object",
            "properties": {**required, **(optional or {})},
            "required": list(required),
            "additionalProperties": False,
        },
    }


SCHEMAS = [
    _schema(
        "get_games",
        "Download a player's most recent rated games from Lichess. Call this first: the other "
        "tools only study games already downloaded. Returns the date range, the ratings and "
        "the overall score.",
        {**PLAYER, "max_games": {
            "type": "integer", "minimum": 20, "maximum": 500,
            "description": "How many recent games to get, 20 to 500. 300 is a good start."}},
    ),
    _schema(
        "analyse_rating",
        "Show how a rating moved. Splits the downloaded games into equal blocks in time order; "
        "more games give more blocks. For each block it returns the dates, the start, end, highest "
        "and lowest rating, and the score against what the ratings predict. Also returns breaks of "
        f"{BREAK_DAYS} days or more, and the rating by year over the player's whole history. Use it "
        "to find climbs, slumps and plateaus, and when they happened.",
        PLAYER,
    ),
    _schema(
        "analyse_openings",
        "Group the downloaded games of one colour by opening, and compare each score with what "
        "the ratings predict. Add dates to study only part of the period, such as a slump "
        "found by analyse_rating.",
        {**PLAYER, "colour": {
            "type": "string", "enum": ["white", "black"], "description": "The player's colour."}},
        DATES,
    ),
    _schema(
        "analyse_conditions",
        "Compare results by opponent strength and by what happened in the previous game (won, lost, "
        f"drew, or no game at this speed in the last {SESSION_MINUTES} minutes), each against what the "
        "ratings predict. Also counts how wins and losses ended, such as out of time; those counts "
        "have no luck check. Add dates to study only a slump or climb.",
        PLAYER,
        DATES,
    ),
]


class ToolError(Exception):
    """A mistake the LLM can fix. The message says how."""


class Tools:
    def __init__(self, download=lichess.download, rating_history=lichess.rating_history):
        self.download = download
        self.rating_history = rating_history
        self.games = {}  # (username, speed) -> games

    def call(self, name, args):
        """Run one tool. Errors come back as data so the LLM can correct itself."""
        schema = next((s for s in SCHEMAS if s["name"] == name), None)
        try:
            if schema is None:
                raise ToolError(f"No tool called {name!r}. Use: {', '.join(s['name'] for s in SCHEMAS)}.")
            _check(name, schema["input_schema"], args)
            args = {k: v for k, v in args.items() if k != "why"}
            return getattr(self, name)(**args)
        except (ToolError, lichess.LichessError) as error:
            return {"error": str(error)}

    def _saved(self, username, speed):
        games = self.games.get((username.lower(), speed))
        if games is None:
            raise ToolError(f"No {speed} games downloaded for {username}. Call get_games first.")
        return games

    def get_games(self, username, speed, max_games):
        games = self.download(username, speed, max_games)
        if not games:
            raise ToolError(f"{username} has no rated {speed} games. Try another speed: {', '.join(SPEEDS)}.")
        self.games[(username.lower(), speed)] = games
        return {
            "from": games[0]["date"], "to": games[-1]["date"],
            "rating_start": games[0]["rating"], "rating_end": games[-1]["rating_after"],
            "highest": max(_ratings(games)),
            "lowest": min(_ratings(games)),
            **compare(games),
        }

    def _between(self, username, speed, from_date, to_date, colours=("white", "black")):
        saved = self._saved(username, speed)
        start, end = from_date or saved[0]["date"], to_date or saved[-1]["date"]
        games = [g for g in saved if g["colour"] in colours and start <= g["date"] <= end]
        if not games:
            raise ToolError(
                f"No {' or '.join(colours)} games between {start} and {end}. The downloaded games run "
                f"from {saved[0]['date']} to {saved[-1]['date']}.")
        return start, end, games

    def analyse_rating(self, username, speed):
        games = self._saved(username, speed)
        blocks = _block_count(len(games))
        edges = [round(i * len(games) / blocks) for i in range(blocks + 1)]
        parts = [games[a:b] for a, b in zip(edges, edges[1:])]
        try:
            history = _by_year(self.rating_history(username, speed))
        except lichess.LichessError:
            history = []  # The blocks are still useful without it.
        return {"games_per_block": len(games) // blocks, "blocks": [{
            "from": part[0]["date"], "to": part[-1]["date"],
            "rating_start": part[0]["rating"], "rating_end": part[-1]["rating_after"],
            "change": part[-1]["rating_after"] - part[0]["rating"],
            "highest": max(_ratings(part)),
            "lowest": min(_ratings(part)),
            **compare(part, blocks),
        } for part in parts],
            "breaks": _breaks(games),
            "whole_history": history or "not available from Lichess for this player",
        }

    def analyse_openings(self, username, speed, colour, from_date=None, to_date=None):
        start, end, games = self._between(username, speed, from_date, to_date, [colour])
        groups = _group(games, lambda g: g["opening"])
        ranked = sorted(groups.items(), key=lambda item: -len(item[1]))
        tested = _tested(groups)
        return {
            "from": start, "to": end,
            "all_openings": compare(games),
            "openings": [{"opening": name, **compare(group, tested)} for name, group in ranked[:10]],
            "openings_not_shown": max(0, len(ranked) - 10),
        }

    def analyse_conditions(self, username, speed, from_date=None, to_date=None):
        start, end, games = self._between(username, speed, from_date, to_date)
        saved = self._saved(username, speed)
        before = {id(game): _previous(last, game) for last, game in zip([None, *saved], saved)}
        opponents = _group(games, _strength)
        previous = _group(games, lambda g: before[id(g)])
        tested = _tested(opponents, previous)
        return {
            "from": start, "to": end,
            "all_games": compare(games),
            "how_wins_ended": Counter(g["ending"] for g in games if g["score"] == 1),
            "how_losses_ended": Counter(g["ending"] for g in games if g["score"] == 0),
            "by_opponent": [{"opponent": k, **compare(v, tested)} for k, v in sorted(opponents.items())],
            "by_previous_game": [{"previous_game": k, **compare(v, tested)} for k, v in sorted(previous.items())],
        }


def _group(games, key):
    groups = {}
    for game in games:
        groups.setdefault(key(game), []).append(game)
    return groups


def _tested(*groupings):
    """How many groups are big enough to judge. More of them means a stricter luck check."""
    return max(1, sum(len(group) >= 20 for groups in groupings for group in groups.values()))


def _block_count(games):
    """Blocks of 50 or more games, up to 10 blocks. Short histories get two of 20 or more, or just one."""
    if games >= 100:
        return min(10, games // 50)
    return 2 if games >= 40 else 1


def _breaks(games):
    gaps = [(a, b, int((b["time"] - a["ended"]) / 86_400_000)) for a, b in zip(games, games[1:])]
    return [{
        "break_from": a["date"], "break_to": b["date"], "days": days,
        "rating_before": a["rating_after"], "rating_on_return": b["rating"],
    } for a, b, days in gaps if days >= BREAK_DAYS]


def _by_year(points):
    years = {}
    for day, rating in points:
        years.setdefault(day[:4], []).append(rating)
    return [{"year": year, "rating_end": r[-1], "highest": max(r), "lowest": min(r)} for year, r in years.items()]


def _strength(game):
    gap = game["opponent"] - game["rating"]
    if abs(gap) < 50:
        return "within 50 points"
    return "50+ points stronger" if gap > 0 else "50+ points weaker"


def _previous(last, game):
    if last is None or game["time"] - last["ended"] > SESSION_MINUTES * 60_000:
        return f"none in the last {SESSION_MINUTES} minutes"
    return {1: "won", 0.5: "drew", 0: "lost"}[last["score"]]


def _ratings(games):
    """Every rating held during these games, including the one before the first."""
    return [games[0]["rating"], *(g["rating_after"] for g in games)]


def _check(name, schema, args):
    if not isinstance(args, dict):
        raise ToolError("Arguments must be an object.")
    fields = schema["properties"]
    missing = [f for f in schema["required"] if f not in args]
    unknown = [f for f in args if f not in fields]
    if missing or unknown:
        raise ToolError(f"{name}: missing {missing}, unknown {unknown}. Fix them and try again.")
    for field, value in args.items():
        spec = fields[field]
        if spec["type"] == "integer":
            if type(value) is not int or not spec["minimum"] <= value <= spec["maximum"]:
                raise ToolError(
                    f"{field} must be a whole number from {spec['minimum']} to {spec['maximum']}, not {value!r}.")
        elif not isinstance(value, str) or not value.strip():
            raise ToolError(f"{field} must be text and cannot be empty.")
        elif "enum" in spec and value not in spec["enum"]:
            raise ToolError(f"{field} must be one of {', '.join(spec['enum'])}, not {value!r}.")
        elif field in DATES:
            try:
                valid = date.fromisoformat(value).isoformat() == value
            except ValueError:
                valid = False
            if not valid:
                raise ToolError(f"{field} must be a real date written as YYYY-MM-DD, not {value!r}.")
