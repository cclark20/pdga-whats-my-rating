import pandas as pd

MANUAL_LABEL = "(Manual)"


def build_manual_rounds(name, date, ratings, division, tier="C"):
    """Rows for a hand-entered tournament, shaped like the player's round data.

    `ratings` is one rating per round, in round order.

    `evaluated`/`used` are None, matching not-yet-rated tournaments from the
    PDGA events endpoint — `calculate_rating` overwrites them anyway.
    """
    label = f"{name.strip() or 'Manual entry'} {MANUAL_LABEL}"
    return pd.DataFrame(
        [
            {
                "tournament": label,
                "tournament_url": None,
                "date": pd.Timestamp(date),
                "tier": tier,
                "division": division,
                "round": str(r),
                "rating": int(rating),
                "evaluated": None,
                "used": None,
            }
            for r, rating in enumerate(ratings, start=1)
        ]
    )


def manual_summary(rounds):
    """One row per manual tournament, for display in the New Tournaments table."""
    if rounds.empty:
        return rounds
    return (
        rounds.groupby(["tournament", "date", "tier", "division"], as_index=False)
        .agg(rounds=("round", "count"), avg_round_rating=("rating", "mean"))
        .assign(tournament_url=None)
    )
