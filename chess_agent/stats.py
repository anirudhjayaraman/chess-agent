"""Compares actual scores with the scores that the ratings predict."""

from math import sqrt
from statistics import NormalDist


def expected(rating, opponent):
    """Elo expected score: 0.5 against an equal player."""
    return 1 / (1 + 10 ** ((opponent - rating) / 400))


def compare(games, comparisons=1):
    """Actual score against expected score, and whether the gap could be luck.

    The limit gets stricter as more groups are compared (Bonferroni), because one of
    twenty openings will look unusual by chance. e*(1-e) is the largest variance a game
    with expected score e can have, so the test leans towards "could be luck".
    """
    n = len(games)
    predictions = [expected(g["rating"], g["opponent"]) for g in games]
    actual, predicted = sum(g["score"] for g in games) / n, sum(predictions) / n
    error = sqrt(sum(p * (1 - p) for p in predictions)) / n
    limit = NormalDist().inv_cdf(1 - 0.05 / (2 * comparisons))
    gap = actual - predicted
    if n < 20:
        reading = "too few games to judge"
    elif abs(gap) <= limit * error:
        reading = "could be luck"
    else:
        reading = "better than expected" if gap > 0 else "worse than expected"
    return {
        "games": n,
        "wins": sum(g["score"] == 1 for g in games),
        "draws": sum(g["score"] == 0.5 for g in games),
        "losses": sum(g["score"] == 0 for g in games),
        "score_pct": round(100 * actual, 1),
        "expected_pct": round(100 * predicted, 1),
        "gap": round(100 * gap, 1),
        "gap_needed": round(100 * limit * error, 1),
        "avg_opponent": round(sum(g["opponent"] for g in games) / n),
        "reading": reading,
    }
