# Is anirudhjayaraman better at rapid or blitz?

- Model: claude-opus-5-6
- Date: 2026-12-26T00:22:17+00:00
- LLM queries: 3
- Tools used: get_games, analyse_rating
- Tokens: 8217 in, 1061 out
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
  "highest": 1486,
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

**Why:** See whether the rapid rating lead is lasting or recent.

**Call**

```json
{
  "username": "anirudhjayaraman",
  "speed": "rapid",
  "blocks": 5
}
```

**Result**

```json
{
  "blocks": [
    {
      "from": "2025-09-13",
      "to": "2026-05-29",
      "rating_start": 1500,
      "rating_end": 1433,
      "change": -67,
      "highest": 1458,
      "lowest": 1137,
      "games": 41,
      "wins": 21,
      "draws": 4,
      "losses": 16,
      "score_pct": 56.1,
      "expected_pct": 51.1,
      "gap": 5.0,
      "gap_needed": 19.8,
      "avg_opponent": 1359,
      "reading": "could be luck"
    },
    {
      "from": "2026-05-30",
      "to": "2026-06-22",
      "rating_start": 1433,
      "rating_end": 1391,
      "change": -42,
      "highest": 1453,
      "lowest": 1346,
      "games": 41,
      "wins": 18,
      "draws": 1,
      "losses": 22,
      "score_pct": 45.1,
      "expected_pct": 51.7,
      "gap": -6.6,
      "gap_needed": 19.9,
      "avg_opponent": 1380,
      "reading": "could be luck"
    },
    {
      "from": "2026-06-25",
      "to": "2026-09-13",
      "rating_start": 1391,
      "rating_end": 1388,
      "change": -3,
      "highest": 1405,
      "lowest": 1342,
      "games": 42,
      "wins": 19,
      "draws": 2,
      "losses": 21,
      "score_pct": 47.6,
      "expected_pct": 51.9,
      "gap": -4.3,
      "gap_needed": 19.6,
      "avg_opponent": 1358,
      "reading": "could be luck"
    },
    {
      "from": "2026-09-24",
      "to": "2026-10-28",
      "rating_start": 1388,
      "rating_end": 1448,
      "change": 60,
      "highest": 1461,
      "lowest": 1386,
      "games": 41,
      "wins": 23,
      "draws": 0,
      "losses": 18,
      "score_pct": 56.1,
      "expected_pct": 49.6,
      "gap": 6.5,
      "gap_needed": 20.0,
      "avg_opponent": 1428,
      "reading": "could be luck"
    },
    {
      "from": "2026-10-28",
      "to": "2026-12-25",
      "rating_start": 1448,
      "rating_end": 1456,
      "change": 8,
      "highest": 1486,
      "lowest": 1430,
      "games": 41,
      "wins": 20,
      "draws": 2,
      "losses": 19,
      "score_pct": 51.2,
      "expected_pct": 50.8,
      "gap": 0.5,
      "gap_needed": 19.9,
      "avg_opponent": 1449,
      "reading": "could be luck"
    }
  ]
}
```

## Step 4: `analyse_rating` (LLM query 2)

**Why:** See the blitz trend over the same recent period.

**Call**

```json
{
  "username": "anirudhjayaraman",
  "speed": "blitz",
  "blocks": 5
}
```

**Result**

```json
{
  "blocks": [
    {
      "from": "2026-05-02",
      "to": "2026-05-17",
      "rating_start": 1085,
      "rating_end": 1113,
      "change": 28,
      "highest": 1113,
      "lowest": 1061,
      "games": 60,
      "wins": 30,
      "draws": 4,
      "losses": 26,
      "score_pct": 53.3,
      "expected_pct": 49.6,
      "gap": 3.7,
      "gap_needed": 16.5,
      "avg_opponent": 1086,
      "reading": "could be luck"
    },
    {
      "from": "2026-05-17",
      "to": "2026-05-30",
      "rating_start": 1113,
      "rating_end": 1091,
      "change": -22,
      "highest": 1139,
      "lowest": 1086,
      "games": 60,
      "wins": 27,
      "draws": 2,
      "losses": 31,
      "score_pct": 46.7,
      "expected_pct": 49.7,
      "gap": -3.1,
      "gap_needed": 16.4,
      "avg_opponent": 1109,
      "reading": "could be luck"
    },
    {
      "from": "2026-05-30",
      "to": "2026-06-10",
      "rating_start": 1091,
      "rating_end": 1135,
      "change": 44,
      "highest": 1141,
      "lowest": 1079,
      "games": 60,
      "wins": 34,
      "draws": 0,
      "losses": 26,
      "score_pct": 56.7,
      "expected_pct": 50.7,
      "gap": 6.0,
      "gap_needed": 16.5,
      "avg_opponent": 1102,
      "reading": "could be luck"
    },
    {
      "from": "2026-06-10",
      "to": "2026-06-15",
      "rating_start": 1135,
      "rating_end": 1141,
      "change": 6,
      "highest": 1156,
      "lowest": 1090,
      "games": 60,
      "wins": 28,
      "draws": 4,
      "losses": 28,
      "score_pct": 50.0,
      "expected_pct": 49.2,
      "gap": 0.8,
      "gap_needed": 16.5,
      "avg_opponent": 1127,
      "reading": "could be luck"
    },
    {
      "from": "2026-06-15",
      "to": "2026-12-25",
      "rating_start": 1141,
      "rating_end": 1194,
      "change": 53,
      "highest": 1210,
      "lowest": 1027,
      "games": 60,
      "wins": 27,
      "draws": 6,
      "losses": 27,
      "score_pct": 50.0,
      "expected_pct": 50.2,
      "gap": -0.2,
      "gap_needed": 16.4,
      "avg_opponent": 1126,
      "reading": "could be luck"
    }
  ]
}
```

## Answer

**Probably rapid, though the size of the lead is uncertain.** anirudhjayaraman's latest rapid rating is 1456, against 1194 in blitz, a difference of 262 points.

| | Rapid | Blitz |
|---|---|---|
| Games studied | 206 | 300 |
| Average opponent | 1394 | 1110 |
| Actual score | 51.2% | 51.3% |
| Predicted score | 51.0% | 49.9% |

- **The win rates don't separate them.** The scores are almost identical, but the rapid opponents were rated much higher. In both formats, the score is close to what the ratings predict.
- **The rapid lead looks lasting.** Since late May 2026, rapid has stayed between 1342 and 1486, while blitz has never been above 1210 in these games.

**The main caveat:** Lichess rates each format separately, against different groups of players. The two ratings aren't on exactly the same scale, so 262 points may overstate or understate the true difference in skill.

These numbers also don't show why rapid is higher. Extra thinking time is one possible reason, but I haven't seen any moves.

**Next check:** compare anirudhjayaraman's rank among all players in each format, using the percentile on their Lichess stats pages. That is a fairer comparison than the raw ratings.
