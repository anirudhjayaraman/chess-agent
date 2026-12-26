# Is anirudhjayaraman better at rapid or blitz?

- Model: claude-opus-5-6
- Date: 2026-12-26T02:38:45+00:00
- LLM queries: 3
- Tools used: get_games, analyse_rating
- Tokens: 10391 in, 1049 out
- Time: 31.9 seconds

## Step 1: `get_games` (LLM query 1)

**Why:** Get recent rapid games to compare with blitz.

**Call**

```json
{
  "username": "anirudhjayaraman",
  "speed": "rapid",
  "max_games": 300
}
```

**Result**

```json
{
  "from": "2025-09-13",
  "to": "2026-12-25",
  "rating_start": 1500,
  "rating_end": 1456,
  "highest": 1500,
  "lowest": 1137,
  "games": 206,
  "wins": 101,
  "draws": 9,
  "losses": 96,
  "score_pct": 51.2,
  "expected_pct": 51.0,
  "gap": 0.2,
  "gap_needed": 6.8,
  "avg_opponent": 1394,
  "reading": "could be luck"
}
```

## Step 2: `get_games` (LLM query 1)

**Why:** Get recent blitz games to compare with rapid.

**Call**

```json
{
  "username": "anirudhjayaraman",
  "speed": "blitz",
  "max_games": 300
}
```

**Result**

```json
{
  "from": "2026-05-02",
  "to": "2026-12-25",
  "rating_start": 1085,
  "rating_end": 1194,
  "highest": 1210,
  "lowest": 1027,
  "games": 300,
  "wins": 146,
  "draws": 16,
  "losses": 138,
  "score_pct": 51.3,
  "expected_pct": 49.9,
  "gap": 1.4,
  "gap_needed": 5.6,
  "avg_opponent": 1110,
  "reading": "could be luck"
}
```

## Step 3: `analyse_rating` (LLM query 2)

**Why:** See whether the rapid rating is settled or still moving.

**Call**

```json
{
  "username": "anirudhjayaraman",
  "speed": "rapid"
}
```

**Result**

```json
{
  "games_per_block": 51,
  "blocks": [
    {
      "from": "2025-09-13",
      "to": "2026-05-31",
      "rating_start": 1500,
      "rating_end": 1389,
      "change": -111,
      "highest": 1500,
      "lowest": 1137,
      "games": 52,
      "wins": 24,
      "draws": 4,
      "losses": 24,
      "score_pct": 50.0,
      "expected_pct": 51.0,
      "gap": -1.0,
      "gap_needed": 17.1,
      "avg_opponent": 1372,
      "reading": "could be luck"
    },
    {
      "from": "2026-06-01",
      "to": "2026-07-05",
      "rating_start": 1389,
      "rating_end": 1351,
      "change": -38,
      "highest": 1409,
      "lowest": 1346,
      "games": 51,
      "wins": 22,
      "draws": 2,
      "losses": 27,
      "score_pct": 45.1,
      "expected_pct": 52.2,
      "gap": -7.1,
      "gap_needed": 17.3,
      "avg_opponent": 1365,
      "reading": "could be luck"
    },
    {
      "from": "2026-07-06",
      "to": "2026-10-27",
      "rating_start": 1351,
      "rating_end": 1418,
      "change": 67,
      "highest": 1444,
      "lowest": 1342,
      "games": 51,
      "wins": 28,
      "draws": 1,
      "losses": 22,
      "score_pct": 55.9,
      "expected_pct": 50.3,
      "gap": 5.5,
      "gap_needed": 17.3,
      "avg_opponent": 1391,
      "reading": "could be luck"
    },
    {
      "from": "2026-10-27",
      "to": "2026-12-25",
      "rating_start": 1418,
      "rating_end": 1456,
      "change": 38,
      "highest": 1486,
      "lowest": 1418,
      "games": 52,
      "wins": 27,
      "draws": 2,
      "losses": 23,
      "score_pct": 53.8,
      "expected_pct": 50.5,
      "gap": 3.3,
      "gap_needed": 17.1,
      "avg_opponent": 1448,
      "reading": "could be luck"
    }
  ],
  "breaks": [
    {
      "break_from": "2025-09-14",
      "break_to": "2025-11-30",
      "days": 77,
      "rating_before": 1311,
      "rating_on_return": 1311
    },
    {
      "break_from": "2025-11-30",
      "break_to": "2025-12-19",
      "days": 18,
      "rating_before": 1261,
      "rating_on_return": 1261
    },
    {
      "break_from": "2025-12-19",
      "break_to": "2026-03-03",
      "days": 74,
      "rating_before": 1206,
      "rating_on_return": 1206
    },
    {
      "break_from": "2026-03-03",
      "break_to": "2026-04-01",
      "days": 28,
      "rating_before": 1137,
      "rating_on_return": 1137
    },
    {
      "break_from": "2026-04-05",
      "break_to": "2026-05-11",
      "days": 36,
      "rating_before": 1344,
      "rating_on_return": 1344
    },
    {
      "break_from": "2026-07-14",
      "break_to": "2026-09-13",
      "days": 60,
      "rating_before": 1355,
      "rating_on_return": 1355
    },
    {
      "break_from": "2026-10-29",
      "break_to": "2026-11-22",
      "days": 23,
      "rating_before": 1448,
      "rating_on_return": 1448
    }
  ],
  "whole_history": "not available from Lichess for this player"
}
```

## Step 4: `analyse_rating` (LLM query 2)

**Why:** See whether the blitz rating is settled or still moving.

**Call**

```json
{
  "username": "anirudhjayaraman",
  "speed": "blitz"
}
```

**Result**

```json
{
  "games_per_block": 50,
  "blocks": [
    {
      "from": "2026-05-02",
      "to": "2026-05-15",
      "rating_start": 1085,
      "rating_end": 1082,
      "change": -3,
      "highest": 1098,
      "lowest": 1061,
      "games": 50,
      "wins": 23,
      "draws": 3,
      "losses": 24,
      "score_pct": 49.0,
      "expected_pct": 49.9,
      "gap": -0.9,
      "gap_needed": 18.5,
      "avg_opponent": 1081,
      "reading": "could be luck"
    },
    {
      "from": "2026-05-16",
      "to": "2026-05-22",
      "rating_start": 1082,
      "rating_end": 1106,
      "change": 24,
      "highest": 1139,
      "lowest": 1082,
      "games": 50,
      "wins": 26,
      "draws": 2,
      "losses": 22,
      "score_pct": 54.0,
      "expected_pct": 49.8,
      "gap": 4.2,
      "gap_needed": 18.5,
      "avg_opponent": 1110,
      "reading": "could be luck"
    },
    {
      "from": "2026-05-22",
      "to": "2026-06-07",
      "rating_start": 1106,
      "rating_end": 1100,
      "change": -6,
      "highest": 1123,
      "lowest": 1079,
      "games": 50,
      "wins": 24,
      "draws": 1,
      "losses": 25,
      "score_pct": 49.0,
      "expected_pct": 50.4,
      "gap": -1.4,
      "gap_needed": 18.5,
      "avg_opponent": 1098,
      "reading": "could be luck"
    },
    {
      "from": "2026-06-07",
      "to": "2026-06-11",
      "rating_start": 1100,
      "rating_end": 1122,
      "change": 22,
      "highest": 1156,
      "lowest": 1093,
      "games": 50,
      "wins": 26,
      "draws": 1,
      "losses": 23,
      "score_pct": 53.0,
      "expected_pct": 49.3,
      "gap": 3.7,
      "gap_needed": 18.5,
      "avg_opponent": 1128,
      "reading": "could be luck"
    },
    {
      "from": "2026-06-11",
      "to": "2026-06-17",
      "rating_start": 1122,
      "rating_end": 1116,
      "change": -6,
      "highest": 1141,
      "lowest": 1090,
      "games": 50,
      "wins": 22,
      "draws": 4,
      "losses": 24,
      "score_pct": 48.0,
      "expected_pct": 49.0,
      "gap": -1.0,
      "gap_needed": 18.5,
      "avg_opponent": 1123,
      "reading": "could be luck"
    },
    {
      "from": "2026-06-17",
      "to": "2026-12-25",
      "rating_start": 1116,
      "rating_end": 1194,
      "change": 78,
      "highest": 1210,
      "lowest": 1027,
      "games": 50,
      "wins": 25,
      "draws": 5,
      "losses": 20,
      "score_pct": 55.0,
      "expected_pct": 50.8,
      "gap": 4.2,
      "gap_needed": 18.4,
      "avg_opponent": 1121,
      "reading": "could be luck"
    }
  ],
  "breaks": [
    {
      "break_from": "2026-06-17",
      "break_to": "2026-07-19",
      "days": 31,
      "rating_before": 1112,
      "rating_on_return": 1112
    },
    {
      "break_from": "2026-07-20",
      "break_to": "2026-08-17",
      "days": 27,
      "rating_before": 1092,
      "rating_on_return": 1092
    },
    {
      "break_from": "2026-08-24",
      "break_to": "2026-09-30",
      "days": 37,
      "rating_before": 1081,
      "rating_on_return": 1081
    },
    {
      "break_from": "2026-09-30",
      "break_to": "2026-10-16",
      "days": 15,
      "rating_before": 1063,
      "rating_on_return": 1063
    },
    {
      "break_from": "2026-10-16",
      "break_to": "2026-11-04",
      "days": 19,
      "rating_before": 1049,
      "rating_on_return": 1049
    },
    {
      "break_from": "2026-11-04",
      "break_to": "2026-11-28",
      "days": 23,
      "rating_before": 1027,
      "rating_on_return": 1027
    }
  ],
  "whole_history": "not available from Lichess for this player"
}
```

## Answer

**Probably rapid, but these numbers can't settle it.** anirudhjayaraman's rapid rating is 1456 and their blitz rating is 1194. Lichess rates each speed separately, so the 262-point gap is not an exact measure of the difference in skill.

| | Rapid | Blitz |
|---|---|---|
| Games studied | 206 | 300 |
| Latest rating | 1456 | 1194 |
| Range | 1137–1500 | 1027–1210 |
| Average opponent | 1394 | 1110 |
| Actual score | 51.2% | 51.3% |
| Expected score | 51.0% | 49.9% |

- **Scores don't separate them.** They score about 51% at both speeds, close to what the ratings predict. The small differences could be luck.
- **Rapid opponents are rated higher.** They hold that 51% against rapid opponents averaging 1394, compared with 1110 in blitz. Those ratings also come from separate pools.
- **Both ratings have risen lately.** Rapid went from 1351 in early July to 1456 in late December. Blitz climbed from a low of 1027 in November to 1194. Both have moved a lot, so neither looks fully settled.

The results don't show why the ratings differ, and I haven't seen any moves.

**To check next:** compare their percentile rank among Lichess players at each speed. That is a fairer comparison than the raw ratings.
