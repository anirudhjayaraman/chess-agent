# Chess agent

Ask a question about a Lichess player, such as *"Why has thibault's blitz rating stalled?"*.
An LLM (Claude) decides what to look up, runs tools on real games, reads each result, and
decides the next step until it can answer.

An LLM can't do this alone: it doesn't have the player's recent games, and it can't be
trusted to add up hundreds of results.

## How it works

```
question → LLM → tool call → result → LLM (sees everything so far) → ... → answer
```

The agent loop is about 45 lines of plain Python in [`loop.py`](chess_agent/loop.py). It calls
Claude directly, without an agent framework such as LangGraph.
Every call, the reason for it, and its result are shown in the terminal as formatted tables,
and saved in full in `logs/`. Each run is also saved there as a web page; add `--open` to open it.

| Tool | What it does |
|---|---|
| `get_games` | Downloads recent rated games from Lichess |
| `analyse_rating` | Finds climbs, slumps and plateaus. The number of blocks depends on the number of games. Also shows long breaks, and the rating by year where Lichess has it |
| `analyse_openings` | Compares results by opening, for one colour and any dates |
| `analyse_conditions` | Compares results by opponent strength and by the previous game's result, and counts how games ended |

Bad arguments return an error that says how to fix them, so the LLM can correct itself.

## Is it skill or luck?

Scoring 45% against stronger players can be a good result. So the tools compare the actual
score with the score the ratings predict (the Elo formula), and check whether the gap is
bigger than chance would explain. The check gets stricter when many groups are compared.
Fewer than 20 games is always "too few games to judge".

## Run it

You need [uv](https://docs.astral.sh/uv/) and your own Claude API key. Lichess needs no key.

```bash
cp .env.example .env      # then add your key to .env
uv run chess-agent "Why has thibault's blitz rating stalled?"
uv run pytest             # tests need no key
```

## Examples

These are real runs with Claude Opus 5.6. Each log shows every call, result and answer.

| Question | Tools used | LLM queries | Finding | Log |
|---|---|---|---|---|
| How is anirudhjayaraman's blitz rating progressing, and which openings should I work on? | `get_games` ×1<br>`analyse_rating` ×1<br>`analyse_openings` ×6<br>`analyse_conditions` ×2 | 4 | Up from 1085 to 1194, but no opening is a proven weakness | [log](logs/2026-12-26T022926-how-is-anirudhjayaraman-s-blitz-rating-progressing.md) |
| Which Black opening costs anirudhjayaraman the most points in blitz, and is it a real weakness or just luck? | `get_games` ×1<br>`analyse_openings` ×1 | 3 | King's Pawn Game, about 4.8 points below expected over 30 games. Could be luck | [log](logs/2026-12-26T023018-which-black-opening-costs-anirudhjayaraman-the-mos.md) |
| Why did DrNykterstein's bullet rating drop between 2022 and 2024, and has it recovered? | `get_games` ×1<br>`analyse_rating` ×1<br>`analyse_conditions` ×1<br>`analyse_openings` ×2 | 4 | Fell from 3336 to 3028 in two short bursts of play, and is mostly back at 3263. The numbers don't show why | [log](logs/2026-12-26T025108-why-did-drnykterstein-s-bullet-rating-drop-between.md) |
| Has thibault's blitz rating stalled, and is the King's Gambit to blame? | `get_games` ×1<br>`analyse_rating` ×1<br>`analyse_openings` ×4<br>`analyse_conditions` ×2 | 4 | Stalled (1778 to 1777), but the King's Gambit isn't shown to be the cause | [log](logs/2026-12-26T022932-has-thibault-s-blitz-rating-stalled-and-is-the-kin.md) |

**[Demo video](https://www.youtube.com/watch?v=uagpaiFzypw):** the third question again, in a separate run. It took 4 LLM queries and used
`get_games` ×1, `analyse_rating` ×1, `analyse_conditions` ×1 and `analyse_openings` ×2
([log](logs/2026-12-26T044005-why-did-drnykterstein-s-bullet-rating-drop-between.md)).

The agent chooses its own path. In all but the second question it found a swing in the
rating, then looked at the openings and conditions in just those dates before answering. The
second didn't need that, so it answered after two tool calls. Two lines were added to the
prompt after the first and last runs; each log shows the prompt it used.

## Limits

- It sees results, openings and ratings, not moves, so it can show where a player struggles
  but not why.
- Lichess uses Glicko-2 ratings. The Elo formula is a close, simpler stand-in.
- The LLM can still misread a number, so check its answer against the log.
- The check treats games as independent, which is not quite true during a losing streak.
- The check can't allow for the LLM picking dates because the rating moved then, so gaps in a
  chosen slump or climb look bigger than they should.
- "Previous game" only counts games at the same speed.
