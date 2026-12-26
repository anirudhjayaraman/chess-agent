# How is anirudhjayaraman's blitz rating progressing, and which openings should I work on?

- Model: claude-opus-5-6
- Date: 2026-12-26T02:29:26+00:00
- LLM queries: 4
- Tools used: get_games, analyse_rating, analyse_openings, analyse_conditions
- Tokens: 25245 in, 2311 out
- Time: 32.1 seconds

## Step 1: `get_games` (LLM query 1)

**Why:** Download recent blitz games to study rating and openings.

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

## Step 2: `analyse_rating` (LLM query 2)

**Why:** See how the rating moved over the period.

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

## Step 3: `analyse_openings` (LLM query 2)

**Why:** Check White openings against expectation.

**Call**

```json
{
  "username": "anirudhjayaraman",
  "speed": "blitz",
  "colour": "white"
}
```

**Result**

```json
{
  "from": "2026-05-02",
  "to": "2026-12-25",
  "all_openings": {
    "games": 149,
    "wins": 78,
    "draws": 8,
    "losses": 63,
    "score_pct": 55.0,
    "expected_pct": 50.7,
    "gap": 4.3,
    "gap_needed": 7.9,
    "avg_opponent": 1104,
    "reading": "could be luck"
  },
  "openings": [
    {
      "opening": "Queen's Gambit Declined",
      "games": 46,
      "wins": 20,
      "draws": 5,
      "losses": 21,
      "score_pct": 48.9,
      "expected_pct": 49.9,
      "gap": -1.0,
      "gap_needed": 16.3,
      "avg_opponent": 1110,
      "reading": "could be luck"
    },
    {
      "opening": "Queen's Gambit Accepted",
      "games": 22,
      "wins": 11,
      "draws": 2,
      "losses": 9,
      "score_pct": 54.5,
      "expected_pct": 51.1,
      "gap": 3.5,
      "gap_needed": 23.7,
      "avg_opponent": 1088,
      "reading": "could be luck"
    },
    {
      "opening": "Horwitz Defense",
      "games": 15,
      "wins": 7,
      "draws": 0,
      "losses": 8,
      "score_pct": 46.7,
      "expected_pct": 52.5,
      "gap": -5.8,
      "gap_needed": 28.7,
      "avg_opponent": 1096,
      "reading": "too few games to judge"
    },
    {
      "opening": "Queen's Pawn Game",
      "games": 13,
      "wins": 9,
      "draws": 0,
      "losses": 4,
      "score_pct": 69.2,
      "expected_pct": 50.8,
      "gap": 18.4,
      "gap_needed": 31.0,
      "avg_opponent": 1109,
      "reading": "too few games to judge"
    },
    {
      "opening": "Slav Defense",
      "games": 12,
      "wins": 7,
      "draws": 0,
      "losses": 5,
      "score_pct": 58.3,
      "expected_pct": 47.6,
      "gap": 10.7,
      "gap_needed": 31.8,
      "avg_opponent": 1132,
      "reading": "too few games to judge"
    },
    {
      "opening": "Englund Gambit",
      "games": 11,
      "wins": 7,
      "draws": 0,
      "losses": 4,
      "score_pct": 63.6,
      "expected_pct": 52.4,
      "gap": 11.3,
      "gap_needed": 33.4,
      "avg_opponent": 1089,
      "reading": "too few games to judge"
    },
    {
      "opening": "Indian Defense",
      "games": 5,
      "wins": 2,
      "draws": 0,
      "losses": 3,
      "score_pct": 40.0,
      "expected_pct": 56.5,
      "gap": -16.5,
      "gap_needed": 49.4,
      "avg_opponent": 1071,
      "reading": "too few games to judge"
    },
    {
      "opening": "King's Indian Defense",
      "games": 4,
      "wins": 1,
      "draws": 0,
      "losses": 3,
      "score_pct": 25.0,
      "expected_pct": 45.5,
      "gap": -20.5,
      "gap_needed": 55.3,
      "avg_opponent": 1123,
      "reading": "too few games to judge"
    },
    {
      "opening": "Dutch Defense",
      "games": 3,
      "wins": 2,
      "draws": 0,
      "losses": 1,
      "score_pct": 66.7,
      "expected_pct": 53.7,
      "gap": 12.9,
      "gap_needed": 64.5,
      "avg_opponent": 1084,
      "reading": "too few games to judge"
    },
    {
      "opening": "Semi-Slav Defense",
      "games": 3,
      "wins": 1,
      "draws": 1,
      "losses": 1,
      "score_pct": 50.0,
      "expected_pct": 49.9,
      "gap": 0.1,
      "gap_needed": 63.6,
      "avg_opponent": 1119,
      "reading": "too few games to judge"
    }
  ],
  "openings_not_shown": 10
}
```

## Step 4: `analyse_openings` (LLM query 2)

**Why:** Check Black openings against expectation.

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
  "from": "2026-05-02",
  "to": "2026-12-25",
  "all_openings": {
    "games": 151,
    "wins": 68,
    "draws": 8,
    "losses": 75,
    "score_pct": 47.7,
    "expected_pct": 49.1,
    "gap": -1.4,
    "gap_needed": 7.9,
    "avg_opponent": 1116,
    "reading": "could be luck"
  },
  "openings": [
    {
      "opening": "Italian Game",
      "games": 26,
      "wins": 12,
      "draws": 3,
      "losses": 11,
      "score_pct": 51.9,
      "expected_pct": 50.2,
      "gap": 1.7,
      "gap_needed": 19.1,
      "avg_opponent": 1111,
      "reading": "could be luck"
    },
    {
      "opening": "Four Knights Game",
      "games": 19,
      "wins": 8,
      "draws": 2,
      "losses": 9,
      "score_pct": 47.4,
      "expected_pct": 48.1,
      "gap": -0.7,
      "gap_needed": 22.4,
      "avg_opponent": 1120,
      "reading": "too few games to judge"
    },
    {
      "opening": "King's Pawn Game",
      "games": 16,
      "wins": 4,
      "draws": 1,
      "losses": 11,
      "score_pct": 28.1,
      "expected_pct": 49.5,
      "gap": -21.4,
      "gap_needed": 24.3,
      "avg_opponent": 1101,
      "reading": "too few games to judge"
    },
    {
      "opening": "Queen's Pawn Game",
      "games": 13,
      "wins": 7,
      "draws": 0,
      "losses": 6,
      "score_pct": 53.8,
      "expected_pct": 47.8,
      "gap": 6.1,
      "gap_needed": 27.0,
      "avg_opponent": 1135,
      "reading": "too few games to judge"
    },
    {
      "opening": "Ruy Lopez",
      "games": 13,
      "wins": 8,
      "draws": 0,
      "losses": 5,
      "score_pct": 61.5,
      "expected_pct": 49.4,
      "gap": 12.1,
      "gap_needed": 27.1,
      "avg_opponent": 1115,
      "reading": "too few games to judge"
    },
    {
      "opening": "Bishop's Opening",
      "games": 11,
      "wins": 6,
      "draws": 0,
      "losses": 5,
      "score_pct": 54.5,
      "expected_pct": 46.0,
      "gap": 8.5,
      "gap_needed": 29.3,
      "avg_opponent": 1142,
      "reading": "too few games to judge"
    },
    {
      "opening": "Scotch Game",
      "games": 11,
      "wins": 3,
      "draws": 0,
      "losses": 8,
      "score_pct": 27.3,
      "expected_pct": 46.9,
      "gap": -19.6,
      "gap_needed": 29.2,
      "avg_opponent": 1143,
      "reading": "too few games to judge"
    },
    {
      "opening": "Queen's Gambit Declined",
      "games": 6,
      "wins": 0,
      "draws": 0,
      "losses": 6,
      "score_pct": 0.0,
      "expected_pct": 46.5,
      "gap": -46.5,
      "gap_needed": 39.5,
      "avg_opponent": 1134,
      "reading": "too few games to judge"
    },
    {
      "opening": "Zukertort Opening",
      "games": 4,
      "wins": 2,
      "draws": 0,
      "losses": 2,
      "score_pct": 50.0,
      "expected_pct": 50.0,
      "gap": 0.0,
      "gap_needed": 48.8,
      "avg_opponent": 1089,
      "reading": "too few games to judge"
    },
    {
      "opening": "Ponziani Opening",
      "games": 3,
      "wins": 2,
      "draws": 0,
      "losses": 1,
      "score_pct": 66.7,
      "expected_pct": 53.4,
      "gap": 13.2,
      "gap_needed": 56.1,
      "avg_opponent": 1064,
      "reading": "too few games to judge"
    }
  ],
  "openings_not_shown": 23
}
```

## Step 5: `analyse_conditions` (LLM query 3)

**Why:** Check conditions during the slide to 1027.

**Call**

```json
{
  "username": "anirudhjayaraman",
  "speed": "blitz",
  "from_date": "2026-06-17",
  "to_date": "2026-11-27"
}
```

**Result**

```json
{
  "from": "2026-06-17",
  "to": "2026-11-27",
  "all_games": {
    "games": 19,
    "wins": 5,
    "draws": 1,
    "losses": 13,
    "score_pct": 28.9,
    "expected_pct": 50.9,
    "gap": -21.9,
    "gap_needed": 22.2,
    "avg_opponent": 1095,
    "reading": "too few games to judge"
  },
  "how_wins_ended": {
    "out of time": 1,
    "resignation": 2,
    "checkmate": 1,
    "left the game": 1
  },
  "how_losses_ended": {
    "checkmate": 6,
    "resignation": 5,
    "out of time": 2
  },
  "by_opponent": [
    {
      "opponent": "50+ points stronger",
      "games": 2,
      "wins": 0,
      "draws": 0,
      "losses": 2,
      "score_pct": 0.0,
      "expected_pct": 35.5,
      "gap": -35.5,
      "gap_needed": 66.3,
      "avg_opponent": 1195,
      "reading": "too few games to judge"
    },
    {
      "opponent": "50+ points weaker",
      "games": 2,
      "wins": 1,
      "draws": 0,
      "losses": 1,
      "score_pct": 50.0,
      "expected_pct": 64.4,
      "gap": -14.4,
      "gap_needed": 65.8,
      "avg_opponent": 1012,
      "reading": "too few games to judge"
    },
    {
      "opponent": "within 50 points",
      "games": 15,
      "wins": 4,
      "draws": 1,
      "losses": 10,
      "score_pct": 30.0,
      "expected_pct": 51.1,
      "gap": -21.1,
      "gap_needed": 25.2,
      "avg_opponent": 1093,
      "reading": "too few games to judge"
    }
  ],
  "by_previous_game": [
    {
      "previous_game": "drew",
      "games": 1,
      "wins": 1,
      "draws": 0,
      "losses": 0,
      "score_pct": 100.0,
      "expected_pct": 56.7,
      "gap": 43.3,
      "gap_needed": 97.1,
      "avg_opponent": 1063,
      "reading": "too few games to judge"
    },
    {
      "previous_game": "lost",
      "games": 4,
      "wins": 1,
      "draws": 1,
      "losses": 2,
      "score_pct": 37.5,
      "expected_pct": 50.3,
      "gap": -12.8,
      "gap_needed": 48.8,
      "avg_opponent": 1103,
      "reading": "too few games to judge"
    },
    {
      "previous_game": "none in the last 30 minutes",
      "games": 10,
      "wins": 2,
      "draws": 0,
      "losses": 8,
      "score_pct": 20.0,
      "expected_pct": 48.8,
      "gap": -28.8,
      "gap_needed": 30.7,
      "avg_opponent": 1102,
      "reading": "too few games to judge"
    },
    {
      "previous_game": "won",
      "games": 4,
      "wins": 1,
      "draws": 0,
      "losses": 3,
      "score_pct": 25.0,
      "expected_pct": 55.4,
      "gap": -30.4,
      "gap_needed": 47.7,
      "avg_opponent": 1079,
      "reading": "too few games to judge"
    }
  ]
}
```

## Step 6: `analyse_conditions` (LLM query 3)

**Why:** Check conditions during the climb from 1027.

**Call**

```json
{
  "username": "anirudhjayaraman",
  "speed": "blitz",
  "from_date": "2026-11-28",
  "to_date": "2026-12-25"
}
```

**Result**

```json
{
  "from": "2026-11-28",
  "to": "2026-12-25",
  "all_games": {
    "games": 33,
    "wins": 20,
    "draws": 4,
    "losses": 9,
    "score_pct": 66.7,
    "expected_pct": 50.4,
    "gap": 16.3,
    "gap_needed": 16.8,
    "avg_opponent": 1138,
    "reading": "could be luck"
  },
  "how_wins_ended": {
    "left the game": 2,
    "out of time": 2,
    "resignation": 11,
    "checkmate": 5
  },
  "how_losses_ended": {
    "resignation": 5,
    "checkmate": 2,
    "out of time": 2
  },
  "by_opponent": [
    {
      "opponent": "50+ points stronger",
      "games": 5,
      "wins": 2,
      "draws": 1,
      "losses": 2,
      "score_pct": 50.0,
      "expected_pct": 39.2,
      "gap": 10.8,
      "gap_needed": 42.7,
      "avg_opponent": 1236,
      "reading": "too few games to judge"
    },
    {
      "opponent": "50+ points weaker",
      "games": 5,
      "wins": 2,
      "draws": 2,
      "losses": 1,
      "score_pct": 60.0,
      "expected_pct": 63.3,
      "gap": -3.3,
      "gap_needed": 41.9,
      "avg_opponent": 1016,
      "reading": "too few games to judge"
    },
    {
      "opponent": "within 50 points",
      "games": 23,
      "wins": 16,
      "draws": 1,
      "losses": 6,
      "score_pct": 71.7,
      "expected_pct": 50.0,
      "gap": 21.7,
      "gap_needed": 20.4,
      "avg_opponent": 1144,
      "reading": "better than expected"
    }
  ],
  "by_previous_game": [
    {
      "previous_game": "drew",
      "games": 4,
      "wins": 2,
      "draws": 0,
      "losses": 2,
      "score_pct": 50.0,
      "expected_pct": 53.5,
      "gap": -3.5,
      "gap_needed": 48.8,
      "avg_opponent": 1118,
      "reading": "too few games to judge"
    },
    {
      "previous_game": "lost",
      "games": 3,
      "wins": 0,
      "draws": 0,
      "losses": 3,
      "score_pct": 0.0,
      "expected_pct": 44.4,
      "gap": -44.4,
      "gap_needed": 56.2,
      "avg_opponent": 1208,
      "reading": "too few games to judge"
    },
    {
      "previous_game": "none in the last 30 minutes",
      "games": 15,
      "wins": 11,
      "draws": 3,
      "losses": 1,
      "score_pct": 83.3,
      "expected_pct": 51.5,
      "gap": 31.8,
      "gap_needed": 24.8,
      "avg_opponent": 1123,
      "reading": "too few games to judge"
    },
    {
      "previous_game": "won",
      "games": 11,
      "wins": 7,
      "draws": 1,
      "losses": 3,
      "score_pct": 68.2,
      "expected_pct": 49.4,
      "gap": 18.8,
      "gap_needed": 29.3,
      "avg_opponent": 1147,
      "reading": "too few games to judge"
    }
  ]
}
```

## Step 7: `analyse_openings` (LLM query 3)

**Why:** Check White openings during the slide.

**Call**

```json
{
  "username": "anirudhjayaraman",
  "speed": "blitz",
  "colour": "white",
  "from_date": "2026-06-17",
  "to_date": "2026-11-27"
}
```

**Result**

```json
{
  "from": "2026-06-17",
  "to": "2026-11-27",
  "all_openings": {
    "games": 10,
    "wins": 3,
    "draws": 0,
    "losses": 7,
    "score_pct": 30.0,
    "expected_pct": 51.9,
    "gap": -21.9,
    "gap_needed": 30.5,
    "avg_opponent": 1092,
    "reading": "too few games to judge"
  },
  "openings": [
    {
      "opening": "Slav Defense",
      "games": 2,
      "wins": 0,
      "draws": 0,
      "losses": 2,
      "score_pct": 0.0,
      "expected_pct": 44.6,
      "gap": -44.6,
      "gap_needed": 67.8,
      "avg_opponent": 1134,
      "reading": "too few games to judge"
    },
    {
      "opening": "Queen's Gambit Accepted",
      "games": 2,
      "wins": 0,
      "draws": 0,
      "losses": 2,
      "score_pct": 0.0,
      "expected_pct": 47.6,
      "gap": -47.6,
      "gap_needed": 69.0,
      "avg_opponent": 1115,
      "reading": "too few games to judge"
    },
    {
      "opening": "Queen's Gambit Declined",
      "games": 2,
      "wins": 1,
      "draws": 0,
      "losses": 1,
      "score_pct": 50.0,
      "expected_pct": 50.4,
      "gap": -0.4,
      "gap_needed": 69.2,
      "avg_opponent": 1104,
      "reading": "too few games to judge"
    },
    {
      "opening": "Queen's Pawn Game",
      "games": 1,
      "wins": 1,
      "draws": 0,
      "losses": 0,
      "score_pct": 100.0,
      "expected_pct": 56.7,
      "gap": 43.3,
      "gap_needed": 97.1,
      "avg_opponent": 1063,
      "reading": "too few games to judge"
    },
    {
      "opening": "Horwitz Defense",
      "games": 1,
      "wins": 1,
      "draws": 0,
      "losses": 0,
      "score_pct": 100.0,
      "expected_pct": 70.8,
      "gap": 29.2,
      "gap_needed": 89.1,
      "avg_opponent": 961,
      "reading": "too few games to judge"
    },
    {
      "opening": "Old Indian Defense",
      "games": 1,
      "wins": 0,
      "draws": 0,
      "losses": 1,
      "score_pct": 0.0,
      "expected_pct": 58.0,
      "gap": -58.0,
      "gap_needed": 96.7,
      "avg_opponent": 1063,
      "reading": "too few games to judge"
    },
    {
      "opening": "King's Indian Defense",
      "games": 1,
      "wins": 0,
      "draws": 0,
      "losses": 1,
      "score_pct": 0.0,
      "expected_pct": 48.4,
      "gap": -48.4,
      "gap_needed": 97.9,
      "avg_opponent": 1133,
      "reading": "too few games to judge"
    }
  ],
  "openings_not_shown": 0
}
```

## Step 8: `analyse_openings` (LLM query 3)

**Why:** Check Black openings during the slide.

**Call**

```json
{
  "username": "anirudhjayaraman",
  "speed": "blitz",
  "colour": "black",
  "from_date": "2026-06-17",
  "to_date": "2026-11-27"
}
```

**Result**

```json
{
  "from": "2026-06-17",
  "to": "2026-11-27",
  "all_openings": {
    "games": 9,
    "wins": 2,
    "draws": 1,
    "losses": 6,
    "score_pct": 27.8,
    "expected_pct": 49.7,
    "gap": -22.0,
    "gap_needed": 32.4,
    "avg_opponent": 1098,
    "reading": "too few games to judge"
  },
  "openings": [
    {
      "opening": "Italian Game",
      "games": 2,
      "wins": 0,
      "draws": 1,
      "losses": 1,
      "score_pct": 25.0,
      "expected_pct": 51.6,
      "gap": -26.6,
      "gap_needed": 68.9,
      "avg_opponent": 1090,
      "reading": "too few games to judge"
    },
    {
      "opening": "King's Pawn Game",
      "games": 2,
      "wins": 0,
      "draws": 0,
      "losses": 2,
      "score_pct": 0.0,
      "expected_pct": 54.2,
      "gap": -54.2,
      "gap_needed": 69.0,
      "avg_opponent": 1067,
      "reading": "too few games to judge"
    },
    {
      "opening": "Queen's Gambit Declined",
      "games": 1,
      "wins": 0,
      "draws": 0,
      "losses": 1,
      "score_pct": 0.0,
      "expected_pct": 35.1,
      "gap": -35.1,
      "gap_needed": 93.5,
      "avg_opponent": 1227,
      "reading": "too few games to judge"
    },
    {
      "opening": "Scotch Game",
      "games": 1,
      "wins": 0,
      "draws": 0,
      "losses": 1,
      "score_pct": 0.0,
      "expected_pct": 44.3,
      "gap": -44.3,
      "gap_needed": 97.4,
      "avg_opponent": 1158,
      "reading": "too few games to judge"
    },
    {
      "opening": "Mikenas Defense",
      "games": 1,
      "wins": 1,
      "draws": 0,
      "losses": 0,
      "score_pct": 100.0,
      "expected_pct": 49.3,
      "gap": 50.7,
      "gap_needed": 98.0,
      "avg_opponent": 1118,
      "reading": "too few games to judge"
    },
    {
      "opening": "Four Knights Game",
      "games": 1,
      "wins": 1,
      "draws": 0,
      "losses": 0,
      "score_pct": 100.0,
      "expected_pct": 53.7,
      "gap": 46.3,
      "gap_needed": 97.7,
      "avg_opponent": 1043,
      "reading": "too few games to judge"
    },
    {
      "opening": "Zukertort Opening",
      "games": 1,
      "wins": 0,
      "draws": 0,
      "losses": 1,
      "score_pct": 0.0,
      "expected_pct": 53.7,
      "gap": -53.7,
      "gap_needed": 97.7,
      "avg_opponent": 1023,
      "reading": "too few games to judge"
    }
  ],
  "openings_not_shown": 0
}
```

## Step 9: `analyse_openings` (LLM query 3)

**Why:** Check White openings during the climb.

**Call**

```json
{
  "username": "anirudhjayaraman",
  "speed": "blitz",
  "colour": "white",
  "from_date": "2026-11-28",
  "to_date": "2026-12-25"
}
```

**Result**

```json
{
  "from": "2026-11-28",
  "to": "2026-12-25",
  "all_openings": {
    "games": 17,
    "wins": 11,
    "draws": 2,
    "losses": 4,
    "score_pct": 70.6,
    "expected_pct": 50.1,
    "gap": 20.5,
    "gap_needed": 23.3,
    "avg_opponent": 1131,
    "reading": "too few games to judge"
  },
  "openings": [
    {
      "opening": "Queen's Gambit Declined",
      "games": 4,
      "wins": 2,
      "draws": 1,
      "losses": 1,
      "score_pct": 62.5,
      "expected_pct": 48.2,
      "gap": 14.3,
      "gap_needed": 47.2,
      "avg_opponent": 1143,
      "reading": "too few games to judge"
    },
    {
      "opening": "Queen's Pawn Game",
      "games": 4,
      "wins": 3,
      "draws": 0,
      "losses": 1,
      "score_pct": 75.0,
      "expected_pct": 52.9,
      "gap": 22.1,
      "gap_needed": 48.9,
      "avg_opponent": 1115,
      "reading": "too few games to judge"
    },
    {
      "opening": "Queen's Gambit Accepted",
      "games": 3,
      "wins": 2,
      "draws": 1,
      "losses": 0,
      "score_pct": 83.3,
      "expected_pct": 51.4,
      "gap": 31.9,
      "gap_needed": 55.8,
      "avg_opponent": 1089,
      "reading": "too few games to judge"
    },
    {
      "opening": "Englund Gambit Declined",
      "games": 1,
      "wins": 1,
      "draws": 0,
      "losses": 0,
      "score_pct": 100.0,
      "expected_pct": 71.2,
      "gap": 28.8,
      "gap_needed": 88.8,
      "avg_opponent": 903,
      "reading": "too few games to judge"
    },
    {
      "opening": "English Defense",
      "games": 1,
      "wins": 1,
      "draws": 0,
      "losses": 0,
      "score_pct": 100.0,
      "expected_pct": 42.7,
      "gap": 57.3,
      "gap_needed": 97.0,
      "avg_opponent": 1218,
      "reading": "too few games to judge"
    },
    {
      "opening": "Semi-Slav Defense",
      "games": 1,
      "wins": 0,
      "draws": 0,
      "losses": 1,
      "score_pct": 0.0,
      "expected_pct": 38.5,
      "gap": -38.5,
      "gap_needed": 95.4,
      "avg_opponent": 1238,
      "reading": "too few games to judge"
    },
    {
      "opening": "Englund Gambit",
      "games": 1,
      "wins": 1,
      "draws": 0,
      "losses": 0,
      "score_pct": 100.0,
      "expected_pct": 53.0,
      "gap": 47.0,
      "gap_needed": 97.8,
      "avg_opponent": 1127,
      "reading": "too few games to judge"
    },
    {
      "opening": "Slav Defense",
      "games": 1,
      "wins": 1,
      "draws": 0,
      "losses": 0,
      "score_pct": 100.0,
      "expected_pct": 44.1,
      "gap": 55.9,
      "gap_needed": 97.3,
      "avg_opponent": 1198,
      "reading": "too few games to judge"
    },
    {
      "opening": "Queen's Gambit",
      "games": 1,
      "wins": 0,
      "draws": 0,
      "losses": 1,
      "score_pct": 0.0,
      "expected_pct": 43.7,
      "gap": -43.7,
      "gap_needed": 97.2,
      "avg_opponent": 1246,
      "reading": "too few games to judge"
    }
  ],
  "openings_not_shown": 0
}
```

## Step 10: `analyse_openings` (LLM query 3)

**Why:** Check Black openings during the climb.

**Call**

```json
{
  "username": "anirudhjayaraman",
  "speed": "blitz",
  "colour": "black",
  "from_date": "2026-11-28",
  "to_date": "2026-12-25"
}
```

**Result**

```json
{
  "from": "2026-11-28",
  "to": "2026-12-25",
  "all_openings": {
    "games": 16,
    "wins": 9,
    "draws": 2,
    "losses": 5,
    "score_pct": 62.5,
    "expected_pct": 50.7,
    "gap": 11.8,
    "gap_needed": 24.4,
    "avg_opponent": 1146,
    "reading": "too few games to judge"
  },
  "openings": [
    {
      "opening": "Bishop's Opening",
      "games": 3,
      "wins": 2,
      "draws": 0,
      "losses": 1,
      "score_pct": 66.7,
      "expected_pct": 50.2,
      "gap": 16.4,
      "gap_needed": 56.4,
      "avg_opponent": 1134,
      "reading": "too few games to judge"
    },
    {
      "opening": "Italian Game",
      "games": 3,
      "wins": 1,
      "draws": 1,
      "losses": 1,
      "score_pct": 50.0,
      "expected_pct": 52.2,
      "gap": -2.2,
      "gap_needed": 56.0,
      "avg_opponent": 1177,
      "reading": "too few games to judge"
    },
    {
      "opening": "King's Pawn Game",
      "games": 2,
      "wins": 1,
      "draws": 1,
      "losses": 0,
      "score_pct": 75.0,
      "expected_pct": 51.9,
      "gap": 23.1,
      "gap_needed": 69.1,
      "avg_opponent": 1100,
      "reading": "too few games to judge"
    },
    {
      "opening": "Ruy Lopez",
      "games": 2,
      "wins": 1,
      "draws": 0,
      "losses": 1,
      "score_pct": 50.0,
      "expected_pct": 53.2,
      "gap": -3.2,
      "gap_needed": 68.9,
      "avg_opponent": 1129,
      "reading": "too few games to judge"
    },
    {
      "opening": "Scotch Game",
      "games": 2,
      "wins": 0,
      "draws": 0,
      "losses": 2,
      "score_pct": 0.0,
      "expected_pct": 49.1,
      "gap": -49.1,
      "gap_needed": 69.1,
      "avg_opponent": 1166,
      "reading": "too few games to judge"
    },
    {
      "opening": "Queen's Pawn Game",
      "games": 2,
      "wins": 2,
      "draws": 0,
      "losses": 0,
      "score_pct": 100.0,
      "expected_pct": 46.7,
      "gap": 53.3,
      "gap_needed": 69.0,
      "avg_opponent": 1212,
      "reading": "too few games to judge"
    },
    {
      "opening": "Petrov's Defense",
      "games": 1,
      "wins": 1,
      "draws": 0,
      "losses": 0,
      "score_pct": 100.0,
      "expected_pct": 54.4,
      "gap": 45.6,
      "gap_needed": 97.6,
      "avg_opponent": 1040,
      "reading": "too few games to judge"
    },
    {
      "opening": "Vienna Gambit, with Max Lange Defense",
      "games": 1,
      "wins": 1,
      "draws": 0,
      "losses": 0,
      "score_pct": 100.0,
      "expected_pct": 46.7,
      "gap": 53.3,
      "gap_needed": 97.8,
      "avg_opponent": 1151,
      "reading": "too few games to judge"
    }
  ],
  "openings_not_shown": 0
}
```

## Answer

anirudhjayaraman's blitz rating is up, from 1085 to 1194 over 300 games (2 May to 25 December 2026), but no opening is a proven weakness.

**Rating**
- It stayed between 1061 and 1156 until mid-June.
- It then slid to 1027 by November, over only 19 games with several long breaks.
- From 28 November it climbed quickly, peaking at 1210. That run scored 66.7% against 50.4% expected over 33 games, just short of ruling out luck.

The openings played in the slide and the climb are too thinly spread to explain either one.

**Openings**
- **White:** 55.0% against 50.7% expected. The most common opening, the Queen's Gambit Declined, scored about as predicted over 46 games.
- **Black:** 47.7% against 49.1% expected, also within luck.

The lowest Black scores are leads to check, as each has too few games to judge:

| Opening as Black | Games | Score | Expected |
|---|---|---|---|
| King's Pawn Game | 16 | 28.1% | 49.5% |
| Scotch Game | 11 | 27.3% | 46.9% |
| Queen's Gambit Declined | 6 | 0% | 46.5% |

**Check next:** Review the 11 King's Pawn Game losses as Black, looking for a mistake that repeats. If one does, work on that first. If not, the opening probably isn't the problem. These numbers don't show the moves, so they can't say why those games were lost.
