# Why did DrNykterstein's bullet rating drop between 2022 and 2024, and has it recovered?

- Model: claude-opus-5-6
- Date: 2026-12-26T02:51:08+00:00
- LLM queries: 4
- Tools used: get_games, analyse_rating, analyse_conditions, analyse_openings
- Tokens: 18034 in, 1485 out
- Time: 37.1 seconds

## Step 1: `get_games` (LLM query 1)

**Why:** Download recent bullet games to see what period they cover.

**Call**

```json
{
  "username": "DrNykterstein",
  "speed": "bullet",
  "max_games": 500
}
```

**Result**

```json
{
  "from": "2022-03-14",
  "to": "2026-10-06",
  "rating_start": 3227,
  "rating_end": 3263,
  "highest": 3367,
  "lowest": 2988,
  "games": 500,
  "wins": 363,
  "draws": 36,
  "losses": 101,
  "score_pct": 76.2,
  "expected_pct": 74.8,
  "gap": 1.4,
  "gap_needed": 3.7,
  "avg_opponent": 3006,
  "reading": "could be luck"
}
```

## Step 2: `analyse_rating` (LLM query 2)

**Why:** Find when the rating fell and whether it came back.

**Call**

```json
{
  "username": "DrNykterstein",
  "speed": "bullet"
}
```

**Result**

```json
{
  "games_per_block": 50,
  "blocks": [
    {
      "from": "2022-03-14",
      "to": "2022-03-18",
      "rating_start": 3227,
      "rating_end": 3262,
      "change": 35,
      "highest": 3266,
      "lowest": 3216,
      "games": 50,
      "wins": 40,
      "draws": 1,
      "losses": 9,
      "score_pct": 81.0,
      "expected_pct": 75.3,
      "gap": 5.7,
      "gap_needed": 17.1,
      "avg_opponent": 3049,
      "reading": "could be luck"
    },
    {
      "from": "2022-03-18",
      "to": "2022-04-01",
      "rating_start": 3262,
      "rating_end": 3283,
      "change": 21,
      "highest": 3283,
      "lowest": 3221,
      "games": 50,
      "wins": 38,
      "draws": 2,
      "losses": 10,
      "score_pct": 78.0,
      "expected_pct": 75.2,
      "gap": 2.8,
      "gap_needed": 17.1,
      "avg_opponent": 3057,
      "reading": "could be luck"
    },
    {
      "from": "2022-04-01",
      "to": "2022-04-04",
      "rating_start": 3283,
      "rating_end": 3313,
      "change": 30,
      "highest": 3324,
      "lowest": 3282,
      "games": 50,
      "wins": 46,
      "draws": 1,
      "losses": 3,
      "score_pct": 93.0,
      "expected_pct": 87.8,
      "gap": 5.2,
      "gap_needed": 12.3,
      "avg_opponent": 2691,
      "reading": "could be luck"
    },
    {
      "from": "2022-04-04",
      "to": "2022-06-20",
      "rating_start": 3313,
      "rating_end": 3286,
      "change": -27,
      "highest": 3334,
      "lowest": 3286,
      "games": 50,
      "wins": 33,
      "draws": 5,
      "losses": 12,
      "score_pct": 71.0,
      "expected_pct": 76.0,
      "gap": -5.0,
      "gap_needed": 16.0,
      "avg_opponent": 3073,
      "reading": "could be luck"
    },
    {
      "from": "2022-06-20",
      "to": "2022-06-27",
      "rating_start": 3286,
      "rating_end": 3250,
      "change": -36,
      "highest": 3287,
      "lowest": 3236,
      "games": 50,
      "wins": 28,
      "draws": 6,
      "losses": 16,
      "score_pct": 62.0,
      "expected_pct": 68.8,
      "gap": -6.8,
      "gap_needed": 18.4,
      "avg_opponent": 3127,
      "reading": "could be luck"
    },
    {
      "from": "2022-06-27",
      "to": "2022-08-23",
      "rating_start": 3250,
      "rating_end": 3295,
      "change": 45,
      "highest": 3305,
      "lowest": 3250,
      "games": 50,
      "wins": 36,
      "draws": 6,
      "losses": 8,
      "score_pct": 78.0,
      "expected_pct": 71.0,
      "gap": 7.0,
      "gap_needed": 17.6,
      "avg_opponent": 3119,
      "reading": "could be luck"
    },
    {
      "from": "2022-08-23",
      "to": "2023-07-15",
      "rating_start": 3295,
      "rating_end": 3239,
      "change": -56,
      "highest": 3367,
      "lowest": 3233,
      "games": 50,
      "wins": 36,
      "draws": 5,
      "losses": 9,
      "score_pct": 77.0,
      "expected_pct": 75.9,
      "gap": 1.1,
      "gap_needed": 16.2,
      "avg_opponent": 3058,
      "reading": "could be luck"
    },
    {
      "from": "2023-07-15",
      "to": "2024-06-22",
      "rating_start": 3239,
      "rating_end": 3079,
      "change": -160,
      "highest": 3239,
      "lowest": 3079,
      "games": 50,
      "wins": 34,
      "draws": 2,
      "losses": 14,
      "score_pct": 70.0,
      "expected_pct": 77.8,
      "gap": -7.8,
      "gap_needed": 15.6,
      "avg_opponent": 2905,
      "reading": "could be luck"
    },
    {
      "from": "2024-06-22",
      "to": "2025-05-24",
      "rating_start": 3079,
      "rating_end": 3181,
      "change": 102,
      "highest": 3196,
      "lowest": 2988,
      "games": 50,
      "wins": 35,
      "draws": 5,
      "losses": 10,
      "score_pct": 75.0,
      "expected_pct": 70.8,
      "gap": 4.2,
      "gap_needed": 16.9,
      "avg_opponent": 2912,
      "reading": "could be luck"
    },
    {
      "from": "2025-05-24",
      "to": "2026-10-06",
      "rating_start": 3181,
      "rating_end": 3263,
      "change": 82,
      "highest": 3289,
      "lowest": 3170,
      "games": 50,
      "wins": 37,
      "draws": 3,
      "losses": 10,
      "score_pct": 77.0,
      "expected_pct": 69.7,
      "gap": 7.3,
      "gap_needed": 17.6,
      "avg_opponent": 3072,
      "reading": "could be luck"
    }
  ],
  "breaks": [
    {
      "break_from": "2022-04-16",
      "break_to": "2022-05-27",
      "days": 40,
      "rating_before": 3297,
      "rating_on_return": 3297
    },
    {
      "break_from": "2022-05-27",
      "break_to": "2022-06-20",
      "days": 23,
      "rating_before": 3319,
      "rating_on_return": 3319
    },
    {
      "break_from": "2022-06-29",
      "break_to": "2022-08-23",
      "days": 54,
      "rating_before": 3288,
      "rating_on_return": 3288
    },
    {
      "break_from": "2022-08-23",
      "break_to": "2023-07-15",
      "days": 326,
      "rating_before": 3336,
      "rating_on_return": 3336
    },
    {
      "break_from": "2023-07-15",
      "break_to": "2024-06-22",
      "days": 342,
      "rating_before": 3208,
      "rating_on_return": 3208
    },
    {
      "break_from": "2024-06-22",
      "break_to": "2025-05-24",
      "days": 336,
      "rating_before": 3028,
      "rating_on_return": 3028
    },
    {
      "break_from": "2025-05-24",
      "break_to": "2025-11-25",
      "days": 184,
      "rating_before": 3218,
      "rating_on_return": 3218
    },
    {
      "break_from": "2025-11-25",
      "break_to": "2026-01-19",
      "days": 54,
      "rating_before": 3233,
      "rating_on_return": 3233
    },
    {
      "break_from": "2026-01-19",
      "break_to": "2026-03-17",
      "days": 57,
      "rating_before": 3276,
      "rating_on_return": 3276
    },
    {
      "break_from": "2026-03-17",
      "break_to": "2026-10-06",
      "days": 202,
      "rating_before": 3243,
      "rating_on_return": 3243
    }
  ],
  "whole_history": "not available from Lichess for this player"
}
```

## Step 3: `analyse_conditions` (LLM query 3)

**Why:** Check opponents and game endings during the drop.

**Call**

```json
{
  "username": "DrNykterstein",
  "speed": "bullet",
  "from_date": "2023-07-15",
  "to_date": "2024-06-22"
}
```

**Result**

```json
{
  "from": "2023-07-15",
  "to": "2024-06-22",
  "all_games": {
    "games": 95,
    "wins": 65,
    "draws": 7,
    "losses": 23,
    "score_pct": 72.1,
    "expected_pct": 80.6,
    "gap": -8.5,
    "gap_needed": 7.6,
    "avg_opponent": 2894,
    "reading": "worse than expected"
  },
  "how_wins_ended": {
    "out of time": 6,
    "resignation": 47,
    "checkmate": 12
  },
  "how_losses_ended": {
    "resignation": 16,
    "out of time": 7
  },
  "by_opponent": [
    {
      "opponent": "50+ points weaker",
      "games": 95,
      "wins": 65,
      "draws": 7,
      "losses": 23,
      "score_pct": 72.1,
      "expected_pct": 80.6,
      "gap": -8.5,
      "gap_needed": 9.2,
      "avg_opponent": 2894,
      "reading": "could be luck"
    }
  ],
  "by_previous_game": [
    {
      "previous_game": "drew",
      "games": 7,
      "wins": 4,
      "draws": 0,
      "losses": 3,
      "score_pct": 57.1,
      "expected_pct": 83.4,
      "gap": -26.2,
      "gap_needed": 31.9,
      "avg_opponent": 2882,
      "reading": "too few games to judge"
    },
    {
      "previous_game": "lost",
      "games": 22,
      "wins": 16,
      "draws": 3,
      "losses": 3,
      "score_pct": 79.5,
      "expected_pct": 77.5,
      "gap": 2.0,
      "gap_needed": 20.3,
      "avg_opponent": 2912,
      "reading": "could be luck"
    },
    {
      "previous_game": "none in the last 30 minutes",
      "games": 2,
      "wins": 2,
      "draws": 0,
      "losses": 0,
      "score_pct": 100.0,
      "expected_pct": 88.6,
      "gap": 11.4,
      "gap_needed": 50.7,
      "avg_opponent": 2732,
      "reading": "too few games to judge"
    },
    {
      "previous_game": "won",
      "games": 64,
      "wins": 43,
      "draws": 4,
      "losses": 17,
      "score_pct": 70.3,
      "expected_pct": 81.1,
      "gap": -10.8,
      "gap_needed": 11.1,
      "avg_opponent": 2895,
      "reading": "could be luck"
    }
  ]
}
```

## Step 4: `analyse_openings` (LLM query 3)

**Why:** Check White openings during the drop.

**Call**

```json
{
  "username": "DrNykterstein",
  "speed": "bullet",
  "colour": "white",
  "from_date": "2023-07-15",
  "to_date": "2024-06-22"
}
```

**Result**

```json
{
  "from": "2023-07-15",
  "to": "2024-06-22",
  "all_openings": {
    "games": 46,
    "wins": 31,
    "draws": 2,
    "losses": 13,
    "score_pct": 69.6,
    "expected_pct": 80.9,
    "gap": -11.4,
    "gap_needed": 10.8,
    "avg_opponent": 2894,
    "reading": "worse than expected"
  },
  "openings": [
    {
      "opening": "King's Indian Attack",
      "games": 8,
      "wins": 6,
      "draws": 0,
      "losses": 2,
      "score_pct": 75.0,
      "expected_pct": 85.2,
      "gap": -10.2,
      "gap_needed": 22.7,
      "avg_opponent": 2768,
      "reading": "too few games to judge"
    },
    {
      "opening": "Zukertort Opening",
      "games": 7,
      "wins": 4,
      "draws": 1,
      "losses": 2,
      "score_pct": 64.3,
      "expected_pct": 83.3,
      "gap": -19.1,
      "gap_needed": 26.8,
      "avg_opponent": 2867,
      "reading": "too few games to judge"
    },
    {
      "opening": "Ruy Lopez",
      "games": 5,
      "wins": 4,
      "draws": 0,
      "losses": 1,
      "score_pct": 80.0,
      "expected_pct": 68.6,
      "gap": 11.4,
      "gap_needed": 40.6,
      "avg_opponent": 3068,
      "reading": "too few games to judge"
    },
    {
      "opening": "Hungarian Opening",
      "games": 3,
      "wins": 2,
      "draws": 0,
      "losses": 1,
      "score_pct": 66.7,
      "expected_pct": 93.9,
      "gap": -27.3,
      "gap_needed": 26.3,
      "avg_opponent": 2618,
      "reading": "too few games to judge"
    },
    {
      "opening": "King's Indian Attack, with e6",
      "games": 3,
      "wins": 1,
      "draws": 0,
      "losses": 2,
      "score_pct": 33.3,
      "expected_pct": 87.1,
      "gap": -53.7,
      "gap_needed": 34.8,
      "avg_opponent": 2695,
      "reading": "too few games to judge"
    },
    {
      "opening": "French Defense",
      "games": 2,
      "wins": 1,
      "draws": 0,
      "losses": 1,
      "score_pct": 50.0,
      "expected_pct": 85.7,
      "gap": -35.7,
      "gap_needed": 48.4,
      "avg_opponent": 2996,
      "reading": "too few games to judge"
    },
    {
      "opening": "Scandinavian Defense",
      "games": 2,
      "wins": 1,
      "draws": 0,
      "losses": 1,
      "score_pct": 50.0,
      "expected_pct": 71.7,
      "gap": -21.7,
      "gap_needed": 62.0,
      "avg_opponent": 3058,
      "reading": "too few games to judge"
    },
    {
      "opening": "Sicilian Defense",
      "games": 2,
      "wins": 2,
      "draws": 0,
      "losses": 0,
      "score_pct": 100.0,
      "expected_pct": 64.8,
      "gap": 35.2,
      "gap_needed": 65.9,
      "avg_opponent": 3086,
      "reading": "too few games to judge"
    },
    {
      "opening": "Vienna Gambit, with Max Lange Defense",
      "games": 1,
      "wins": 0,
      "draws": 0,
      "losses": 1,
      "score_pct": 0.0,
      "expected_pct": 85.6,
      "gap": -85.6,
      "gap_needed": 68.8,
      "avg_opponent": 3057,
      "reading": "too few games to judge"
    },
    {
      "opening": "English Opening",
      "games": 1,
      "wins": 1,
      "draws": 0,
      "losses": 0,
      "score_pct": 100.0,
      "expected_pct": 94.7,
      "gap": 5.3,
      "gap_needed": 43.8,
      "avg_opponent": 2813,
      "reading": "too few games to judge"
    }
  ],
  "openings_not_shown": 12
}
```

## Step 5: `analyse_openings` (LLM query 3)

**Why:** Check Black openings during the drop.

**Call**

```json
{
  "username": "DrNykterstein",
  "speed": "bullet",
  "colour": "black",
  "from_date": "2023-07-15",
  "to_date": "2024-06-22"
}
```

**Result**

```json
{
  "from": "2023-07-15",
  "to": "2024-06-22",
  "all_openings": {
    "games": 49,
    "wins": 34,
    "draws": 5,
    "losses": 10,
    "score_pct": 74.5,
    "expected_pct": 80.3,
    "gap": -5.8,
    "gap_needed": 10.6,
    "avg_opponent": 2895,
    "reading": "could be luck"
  },
  "openings": [
    {
      "opening": "Queen's Pawn Game",
      "games": 7,
      "wins": 2,
      "draws": 2,
      "losses": 3,
      "score_pct": 42.9,
      "expected_pct": 74.5,
      "gap": -31.6,
      "gap_needed": 31.7,
      "avg_opponent": 3034,
      "reading": "too few games to judge"
    },
    {
      "opening": "Zukertort Opening",
      "games": 4,
      "wins": 3,
      "draws": 1,
      "losses": 0,
      "score_pct": 87.5,
      "expected_pct": 93.4,
      "gap": -5.9,
      "gap_needed": 24.1,
      "avg_opponent": 2741,
      "reading": "too few games to judge"
    },
    {
      "opening": "Torre Attack",
      "games": 4,
      "wins": 3,
      "draws": 0,
      "losses": 1,
      "score_pct": 75.0,
      "expected_pct": 69.1,
      "gap": 5.9,
      "gap_needed": 45.3,
      "avg_opponent": 3079,
      "reading": "too few games to judge"
    },
    {
      "opening": "Pirc Defense",
      "games": 3,
      "wins": 3,
      "draws": 0,
      "losses": 0,
      "score_pct": 100.0,
      "expected_pct": 78.4,
      "gap": 21.6,
      "gap_needed": 43.4,
      "avg_opponent": 2902,
      "reading": "too few games to judge"
    },
    {
      "opening": "Alekhine Defense",
      "games": 3,
      "wins": 2,
      "draws": 1,
      "losses": 0,
      "score_pct": 83.3,
      "expected_pct": 83.6,
      "gap": -0.2,
      "gap_needed": 38.7,
      "avg_opponent": 2881,
      "reading": "too few games to judge"
    },
    {
      "opening": "King's Indian Defense",
      "games": 3,
      "wins": 2,
      "draws": 0,
      "losses": 1,
      "score_pct": 66.7,
      "expected_pct": 87.4,
      "gap": -20.7,
      "gap_needed": 35.0,
      "avg_opponent": 2671,
      "reading": "too few games to judge"
    },
    {
      "opening": "Bird Opening",
      "games": 3,
      "wins": 3,
      "draws": 0,
      "losses": 0,
      "score_pct": 100.0,
      "expected_pct": 75.6,
      "gap": 24.4,
      "gap_needed": 48.4,
      "avg_opponent": 3039,
      "reading": "too few games to judge"
    },
    {
      "opening": "Caro-Kann Defense",
      "games": 3,
      "wins": 3,
      "draws": 0,
      "losses": 0,
      "score_pct": 100.0,
      "expected_pct": 73.3,
      "gap": 26.7,
      "gap_needed": 49.6,
      "avg_opponent": 2969,
      "reading": "too few games to judge"
    },
    {
      "opening": "Scandinavian Defense",
      "games": 3,
      "wins": 3,
      "draws": 0,
      "losses": 0,
      "score_pct": 100.0,
      "expected_pct": 75.1,
      "gap": 24.9,
      "gap_needed": 47.2,
      "avg_opponent": 3020,
      "reading": "too few games to judge"
    },
    {
      "opening": "Modern Defense",
      "games": 3,
      "wins": 1,
      "draws": 1,
      "losses": 1,
      "score_pct": 50.0,
      "expected_pct": 93.3,
      "gap": -43.3,
      "gap_needed": 27.5,
      "avg_opponent": 2591,
      "reading": "too few games to judge"
    }
  ],
  "openings_not_shown": 10
}
```

## Answer

DrNykterstein's bullet rating fell because they scored below what the ratings predicted in two short bursts of play, but the numbers don't show why. It has mostly recovered, though not fully.

**The drop**
- They took breaks of 326 and 342 days, with games only around 15 July 2023 and 22 June 2024.
- The first burst took them from 3336 to 3208, and the second from 3208 to 3028.
- Across those 95 games they scored 72.1%, against an expected 80.6%. I picked these dates because the rating fell, so a gap like this is not proof of a lasting decline.

**Possible causes**
- **Opponents:** all were at least 50 points weaker, so even a 72% score lost rating.
- **Openings:** White did worse than expected overall, but no single opening had enough games to judge.
- **Losing streaks:** there was no sign of worse results straight after a loss.
- **Time:** 7 of the 23 losses were on the clock, which is only a count.
- **Rust:** the long breaks make it plausible, but these numbers can't confirm it.

**The recovery**
From a low of 2988, they climbed to 3263 by October 2026. Their best since May 2025 is 3289, still short of the 3367 peak in the 2022–23 stretch.

**Next check:** review the 23 losses from those two bursts, starting with the 13 as White, to see whether openings, blunders or the clock decided them.
