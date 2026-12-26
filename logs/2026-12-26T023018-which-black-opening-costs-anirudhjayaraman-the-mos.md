# Which Black opening costs anirudhjayaraman the most points in blitz, and is it a real weakness or just luck?

- Model: claude-opus-5-6
- Date: 2026-12-26T02:30:18+00:00
- LLM queries: 3
- Tools used: get_games, analyse_openings
- Tokens: 8355 in, 841 out
- Time: 28.6 seconds

## Step 1: `get_games` (LLM query 1)

**Why:** Download recent blitz games to study Black openings.

**Call**

```json
{
  "username": "anirudhjayaraman",
  "speed": "blitz",
  "max_games": 500
}
```

**Result**

```json
{
  "from": "2026-02-25",
  "to": "2026-12-25",
  "rating_start": 979,
  "rating_end": 1194,
  "highest": 1210,
  "lowest": 935,
  "games": 500,
  "wins": 250,
  "draws": 22,
  "losses": 228,
  "score_pct": 52.2,
  "expected_pct": 49.8,
  "gap": 2.4,
  "gap_needed": 4.3,
  "avg_opponent": 1062,
  "reading": "could be luck"
}
```

## Step 2: `analyse_openings` (LLM query 2)

**Why:** Compare Black openings against rating expectations.

**Call**

```json
{
  "username": "anirudhjayaraman",
  "speed": "blitz",
  "colour": "black"
}
```

**Result**

```json
{
  "from": "2026-02-25",
  "to": "2026-12-25",
  "all_openings": {
    "games": 253,
    "wins": 115,
    "draws": 12,
    "losses": 126,
    "score_pct": 47.8,
    "expected_pct": 49.5,
    "gap": -1.7,
    "gap_needed": 6.1,
    "avg_opponent": 1064,
    "reading": "could be luck"
  },
  "openings": [
    {
      "opening": "Italian Game",
      "games": 39,
      "wins": 18,
      "draws": 3,
      "losses": 18,
      "score_pct": 50.0,
      "expected_pct": 50.5,
      "gap": -0.5,
      "gap_needed": 20.5,
      "avg_opponent": 1067,
      "reading": "could be luck"
    },
    {
      "opening": "King's Pawn Game",
      "games": 30,
      "wins": 10,
      "draws": 1,
      "losses": 19,
      "score_pct": 35.0,
      "expected_pct": 50.9,
      "gap": -15.9,
      "gap_needed": 23.2,
      "avg_opponent": 1040,
      "reading": "could be luck"
    },
    {
      "opening": "Four Knights Game",
      "games": 27,
      "wins": 12,
      "draws": 3,
      "losses": 12,
      "score_pct": 50.0,
      "expected_pct": 48.9,
      "gap": 1.1,
      "gap_needed": 24.6,
      "avg_opponent": 1081,
      "reading": "could be luck"
    },
    {
      "opening": "Queen's Pawn Game",
      "games": 26,
      "wins": 12,
      "draws": 1,
      "losses": 13,
      "score_pct": 48.1,
      "expected_pct": 49.4,
      "gap": -1.3,
      "gap_needed": 25.1,
      "avg_opponent": 1054,
      "reading": "could be luck"
    },
    {
      "opening": "Ruy Lopez",
      "games": 25,
      "wins": 14,
      "draws": 0,
      "losses": 11,
      "score_pct": 56.0,
      "expected_pct": 49.9,
      "gap": 6.1,
      "gap_needed": 25.5,
      "avg_opponent": 1054,
      "reading": "could be luck"
    },
    {
      "opening": "Scotch Game",
      "games": 19,
      "wins": 6,
      "draws": 0,
      "losses": 13,
      "score_pct": 31.6,
      "expected_pct": 49.9,
      "gap": -18.3,
      "gap_needed": 29.2,
      "avg_opponent": 1073,
      "reading": "too few games to judge"
    },
    {
      "opening": "Bishop's Opening",
      "games": 16,
      "wins": 9,
      "draws": 0,
      "losses": 7,
      "score_pct": 56.2,
      "expected_pct": 46.0,
      "gap": 10.2,
      "gap_needed": 31.9,
      "avg_opponent": 1108,
      "reading": "too few games to judge"
    },
    {
      "opening": "Queen's Gambit Declined",
      "games": 9,
      "wins": 1,
      "draws": 0,
      "losses": 8,
      "score_pct": 11.1,
      "expected_pct": 45.9,
      "gap": -34.8,
      "gap_needed": 42.5,
      "avg_opponent": 1099,
      "reading": "too few games to judge"
    },
    {
      "opening": "English Opening",
      "games": 6,
      "wins": 3,
      "draws": 0,
      "losses": 3,
      "score_pct": 50.0,
      "expected_pct": 52.1,
      "gap": -2.1,
      "gap_needed": 51.4,
      "avg_opponent": 1006,
      "reading": "too few games to judge"
    },
    {
      "opening": "Center Game",
      "games": 5,
      "wins": 1,
      "draws": 0,
      "losses": 4,
      "score_pct": 20.0,
      "expected_pct": 50.7,
      "gap": -30.7,
      "gap_needed": 57.1,
      "avg_opponent": 1064,
      "reading": "too few games to judge"
    }
  ],
  "openings_not_shown": 28
}
```

## Answer

**The King's Pawn Game costs anirudhjayaraman the most points among the Black openings shown, but the shortfall could be luck.** It isn't proven to be a real weakness.

These figures come from their last 500 blitz games (25 February to 25 December 2026), 253 of them as Black. The three costliest openings were:

| Opening | Games | Scored | Expected | Points lost (approx.) |
|---|---|---|---|---|
| King's Pawn Game | 30 | 35.0% | 50.9% | 4.8 |
| Scotch Game | 19 | 31.6% | 49.9% | 3.5 |
| Queen's Gambit Declined | 9 | 11.1% | 45.9% | 3.1 |

Here, a point is one win's worth of score, not a rating point.

- **King's Pawn Game:** the gap is 15.9 percentage points, but it would need to be about 23.2 to rule out luck.
- **Scotch and Queen's Gambit Declined:** the Queen's Gambit Declined has the largest gap per game, but both have too few games to judge.
- **Black overall:** they scored 47.8% against an expected 49.5%, which could also be luck.

With this many openings compared, one or two will look bad by chance. Another 28 rarely played openings weren't listed individually. I also haven't seen any moves, so I can't say what caused the losses.

**Next check:** review the 19 King's Pawn Game losses for a mistake that keeps recurring. If there isn't one, there's no good reason here to change openings.
