import json
from types import SimpleNamespace as NS

import pytest

from chess_agent import display, lichess, loop
from chess_agent.cli import load_env, markdown
from chess_agent.lichess import LichessError, simplify
from chess_agent.stats import compare, expected
from chess_agent.tools import SCHEMAS, Tools, _block_count


def game(i=0, score=1.0, colour="white", opening="Italian Game", rating=1500, opponent=1500, day=None):
    return {"time": i, "ended": i, "ending": "resignation", "date": day or f"2026-01-{1 + i // 10:02d}", "colour": colour, "score": score,
            "rating": rating, "rating_after": rating + 5, "opponent": opponent, "opening": opening}


GAMES = [game(i, score=float(i % 4 == 0), colour="white" if i % 2 else "black") for i in range(100)]
BASE = {"why": "test", "username": "Someone", "speed": "blitz"}


@pytest.fixture
def tools():
    tools = Tools(download=lambda *args: GAMES, rating_history=lambda *args: [])
    tools.call("get_games", {**BASE, "max_games": 100})
    return tools


def test_expected_score():
    assert expected(1500, 1500) == 0.5
    assert expected(1500, 1900) == pytest.approx(1 / 11)


def test_losing_to_stronger_players_is_not_a_weakness():
    games = [game(score=float(i % 11 == 0), opponent=1900) for i in range(110)]
    assert compare(games)["gap"] == 0
    assert compare(games)["reading"] == "could be luck"


def test_readings():
    assert compare([game()] * 19)["reading"] == "too few games to judge"
    assert compare([game()] * 20)["reading"] == "better than expected"
    assert compare([game(score=0.0)] * 20)["reading"] == "worse than expected"


def test_more_comparisons_need_a_bigger_gap():
    games = [game(score=float(i < 61)) for i in range(100)]
    assert compare(games)["reading"] == "better than expected"
    assert compare(games, comparisons=10)["reading"] == "could be luck"


def test_simplify_uses_the_players_side():
    raw = {"createdAt": 0, "winner": "white", "opening": {"name": "Sicilian Defense: Najdorf"}, "players": {
        "white": {"user": {"id": "other"}, "rating": 1600},
        "black": {"user": {"id": "someone"}, "rating": 1500, "ratingDiff": -4}}}
    result = simplify(raw, "Someone")
    assert (result["colour"], result["score"], result["rating_after"]) == ("black", 0.0, 1496)
    assert result["opening"] == "Sicilian Defense"
    del raw["winner"]
    assert simplify(raw, "Someone")["score"] == 0.5


def test_rating_blocks_cover_every_game(tools):
    blocks = tools.call("analyse_rating", BASE)["blocks"]
    assert len(blocks) == 2
    assert sum(b["games"] for b in blocks) == 100
    assert all(b["lowest"] <= b["rating_end"] <= b["highest"] for b in blocks)


def test_highest_includes_the_starting_rating():
    falling = [{**game(i, score=0.0, rating=1500 - 10 * i), "rating_after": 1490 - 10 * i} for i in range(20)]
    result = Tools(download=lambda *args: falling).call("get_games", {**BASE, "max_games": 20})
    assert (result["highest"], result["lowest"]) == (1500, 1300)


@pytest.mark.parametrize("games,blocks", [(20, 1), (40, 2), (99, 2), (300, 6), (500, 10)])
def test_block_count_depends_on_the_games(games, blocks):
    assert _block_count(games) == blocks


def test_breaks_and_whole_history():
    day = 86_400_000
    games = [{**game(i), "time": t * day, "ended": t * day} for i, t in enumerate([0, 1, 15, 35])]
    tools = Tools(lambda *a: games, lambda *a: [("2024-01-05", 1500), ("2024-06-01", 1650), ("2025-02-01", 1600)])
    tools.call("get_games", {**BASE, "max_games": 20})
    result = tools.call("analyse_rating", BASE)
    assert [b["days"] for b in result["breaks"]] == [14, 20]
    assert result["whole_history"][0] == {"year": "2024", "rating_end": 1650, "highest": 1650, "lowest": 1500}


def test_rating_works_without_history():
    def fail(*args):
        raise LichessError("Down.")
    tools = Tools(lambda *a: GAMES, fail)
    tools.call("get_games", {**BASE, "max_games": 100})
    assert "not available" in tools.call("analyse_rating", BASE)["whole_history"]


def test_history_months_start_at_zero(monkeypatch):
    monkeypatch.setattr(lichess, "_get", lambda *a: [[{"name": "Blitz", "points": [[2025, 0, 31, 1500]]}]])
    assert lichess.rating_history("someone", "blitz") == [("2025-01-31", 1500)]
    assert lichess.rating_history("someone", "rapid") == []


def test_conditions():
    minute = 60_000
    # start 0 (lost), 10 min later (won), 10 min later (drew), then after an hour (won)
    rows = [(0, 0.0, 1600), (10, 1.0, 1500), (20, 0.5, 1400), (80, 1.0, 1549)]
    games = [{**game(i, score=s, opponent=o), "time": t * minute, "ended": t * minute}
             for i, (t, s, o) in enumerate(rows)]
    games[3]["date"] = "2026-01-02"
    tools = Tools(lambda *a: games)
    tools.call("get_games", {**BASE, "max_games": 20})
    result = tools.call("analyse_conditions", BASE)
    assert {r["opponent"]: r["games"] for r in result["by_opponent"]} == {
        "50+ points stronger": 1, "50+ points weaker": 1, "within 50 points": 2}
    assert {r["previous_game"]: r["games"] for r in result["by_previous_game"]} == {
        "none in the last 30 minutes": 2, "lost": 1, "won": 1}
    assert result["how_losses_ended"] == {"resignation": 1}
    json.dumps(result)


def test_conditions_look_before_the_first_date():
    games = [{**game(0, score=0.0), "date": "2026-01-01"}, {**game(1), "date": "2026-01-02"}]
    tools = Tools(lambda *a: games)
    tools.call("get_games", {**BASE, "max_games": 20})
    result = tools.call("analyse_conditions", {**BASE, "from_date": "2026-01-02"})
    assert [r["previous_game"] for r in result["by_previous_game"]] == ["lost"]


def test_openings_filter_by_colour_and_date(tools):
    result = tools.call("analyse_openings", {
        **BASE, "colour": "white", "from_date": "2026-01-01", "to_date": "2026-01-02"})
    assert result["all_openings"]["games"] == 10


@pytest.mark.parametrize("name,args,hint", [
    ("nope", {}, "get_games"),
    ("analyse_rating", {**BASE, "speed": "rapid"}, "Call get_games first"),
    ("analyse_rating", {**BASE, "blocks": 3}, "unknown ['blocks']"),
    ("get_games", {**BASE, "max_games": True}, "20 to 500"),
    ("analyse_openings", BASE, "missing ['colour']"),
    ("analyse_conditions", {**BASE, "from_date": "2027-01-01"}, "2026-01-10"),
    ("get_games", {**BASE, "max_games": 9999}, "20 to 500"),
    ("get_games", {**BASE, "speed": "fast", "max_games": 50}, "blitz"),
    ("analyse_openings", {**BASE, "colour": "white", "from_date": "last week"}, "YYYY-MM-DD"),
    ("analyse_openings", {**BASE, "colour": "white", "from_date": "2027-01-01"}, "2026-01-10"),
])
def test_errors_say_how_to_fix_them(tools, name, args, hint):
    assert hint in tools.call(name, args)["error"]


def test_lichess_errors_reach_the_llm():
    def fail(*args):
        raise LichessError("Check the spelling.")
    assert Tools(download=fail).call("get_games", {**BASE, "max_games": 50}) == {"error": "Check the spelling."}


def test_every_tool_has_code():
    assert all(callable(getattr(Tools, s["name"])) for s in SCHEMAS)


class FakeClaude:
    """Replies from a list, and records what it was sent."""

    def __init__(self, *replies):
        self.replies, self.sent, self.messages = list(replies), [], self

    def create(self, **request):
        self.sent.append(list(request["messages"]))
        stop, content = self.replies.pop(0)
        return NS(stop_reason=stop, content=content, usage=NS(input_tokens=10, output_tokens=5))


class Block(NS):
    def model_dump(self, **_):
        return dict(vars(self))


def test_loop_sends_all_history_and_logs_every_step():
    call = Block(type="tool_use", id="a", name="get_games", input={**BASE, "max_games": 100})
    bad = Block(type="tool_use", id="b", name="analyse_rating", input={**BASE, "blocks": 99})
    client = FakeClaude(("tool_use", [call]), ("tool_use", [bad]), ("end_turn", [Block(type="text", text="Done.")]))
    result = loop.run(client, "model", "Q?", Tools(lambda *a: GAMES), show=lambda *_: None)
    assert [len(m) for m in client.sent] == [1, 3, 5]
    assert client.sent[2][4]["content"][0]["is_error"] is True
    assert (result["answer"], result["llm_queries"], result["tokens"]["input"]) == ("Done.", 3, 30)
    json.dumps(result)
    assert "Tools used: get_games, analyse_rating" in markdown(result)


def test_loop_stops_at_the_limit_and_on_refusal(monkeypatch):
    monkeypatch.setattr(loop, "MAX_QUERIES", 2)
    call = Block(type="tool_use", id="a", name="get_games", input={})
    quiet = {"show": lambda *_: None}
    assert loop.run(FakeClaude(*[("tool_use", [call])] * 2), "m", "Q?", **quiet)["answer"] is None
    with pytest.raises(loop.AgentError, match="refusal"):
        loop.run(FakeClaude(("refusal", [])), "m", "Q?", **quiet)


def test_env_file(tmp_path, monkeypatch):
    monkeypatch.setenv("CHESS_MODEL", "old")
    monkeypatch.setenv("ANTHROPIC_API_KEY", "shell")
    (tmp_path / ".env").write_text("# note\nCHESS_MODEL='new'\nANTHROPIC_API_KEY=\n")
    load_env(tmp_path / ".env")
    import os
    assert (os.environ["CHESS_MODEL"], os.environ["ANTHROPIC_API_KEY"]) == ("new", "shell")


@pytest.mark.parametrize("name,extra", [
    ("get_games", {"max_games": 100}), ("analyse_rating", {}),
    ("analyse_openings", {"colour": "white"}), ("analyse_conditions", {})])
def test_every_result_can_be_displayed(tools, name, extra):
    text = display.step(name, {**BASE, **extra}, tools.call(name, {**BASE, **extra}))
    tables = [block.splitlines() for block in text.split("\n\n") if block.startswith("|")]
    assert "**WHY** test" in text and tables
    assert all(len({line.count("|") for line in table}) == 1 for table in tables)


def test_display_shows_errors_and_page_blocks_html():
    bad = {"query": 1, "tool": "nope", "args": "oops", "result": {"error": "Try again."}}
    html = display.page({"question": "<script>x</script>", "steps": [bad], "answer": "**Done** <b>now</b>",
                         "model": "m", "llm_queries": 2, "seconds": 1})
    assert "Try again." in html and "<strong>Done</strong>" in html
    assert "<script>" not in html and "<b>" not in html
