"""Downloads public rated games from Lichess. No login or key is needed."""

import json
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime, timezone

HEADERS = {"User-Agent": "chess-agent/0.1", "Accept": "application/x-ndjson"}
ENDINGS = {"mate": "checkmate", "resign": "resignation", "outoftime": "out of time", "timeout": "left the game"}
NOT_PLAYED = {"created", "started", "aborted", "noStart", "unknownFinish", "cheat"}


class LichessError(Exception):
    """Something went wrong. The message says what to try next."""


def download(username, speed, max_games):
    """Return the player's latest rated games, oldest first."""
    query = urllib.parse.urlencode({
        "max": max_games, "rated": "true", "perfType": speed, "opening": "true", "moves": "false",
    })
    raw = _get(f"games/user/{urllib.parse.quote(username, safe='')}?{query}", username)
    games = [simplify(game, username) for game in raw if game.get("status") not in NOT_PLAYED]
    return sorted((g for g in games if g), key=lambda g: g["time"])


def rating_history(username, speed):
    """Return [(date, rating)] for every day played, oldest first. Some players have none."""
    raw = _get(f"user/{urllib.parse.quote(username, safe='')}/rating-history", username)
    for perf in raw[0] if raw else []:
        if perf["name"].lower() == speed.lower():
            # Lichess counts months from 0.
            return [(date(y, m + 1, d).isoformat(), rating) for y, m, d, rating in perf["points"]]
    return []


def _get(path, username):
    """Fetch one address and return a list with the JSON found on each line."""
    url = f"https://lichess.org/api/{path}"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=120) as response:
            return [json.loads(line) for line in response if line.strip()]
    except urllib.error.HTTPError as error:
        if error.code == 404:
            raise LichessError(f"Lichess has no player called {username!r}. Check the spelling.") from None
        if error.code == 429:
            raise LichessError("Lichess is limiting requests. Wait a minute before trying again.") from None
        raise LichessError(f"Lichess returned error {error.code}. Try again later.") from None
    except (OSError, json.JSONDecodeError) as error:
        raise LichessError(f"Could not read games from Lichess: {error}. Try fewer games.") from None


def simplify(game, username):
    """Keep only what the analysis needs, seen from the player's side."""
    players = game["players"]
    colour = next(
        (c for c in ("white", "black")
         if players[c].get("user", {}).get("id") == username.lower()), None)
    if colour is None:
        return None
    me, opponent = players[colour], players["black" if colour == "white" else "white"]
    if "rating" not in me or "rating" not in opponent:
        return None
    winner = game.get("winner")
    return {
        "time": game["createdAt"],
        "ended": game.get("lastMoveAt", game["createdAt"]),
        "ending": ENDINGS.get(game.get("status"), "other"),
        "date": datetime.fromtimestamp(game["createdAt"] / 1000, timezone.utc).date().isoformat(),
        "colour": colour,
        "score": 0.5 if winner is None else float(winner == colour),
        "rating": me["rating"],
        "rating_after": me["rating"] + me.get("ratingDiff", 0),
        "opponent": opponent["rating"],
        "opening": game.get("opening", {}).get("name", "Unknown").split(":")[0],
    }
