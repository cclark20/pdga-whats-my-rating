import pandas as pd
from utils.manual_rounds import build_manual_rounds, manual_summary
from utils.rating_calc import calculate_rating


def test_build_manual_rounds_shape():
    df = build_manual_rounds(" Ice Bowl ", "2026-11-28", [950, 940, 960], "MPO")
    assert len(df) == 3
    assert list(df["round"]) == ["1", "2", "3"]
    assert set(df["tournament"]) == {"Ice Bowl (Manual)"}
    assert list(df["rating"]) == [950, 940, 960]
    assert df["date"].iloc[0] == pd.Timestamp("2026-11-28")


def test_blank_name_gets_default_label():
    df = build_manual_rounds("", "2026-11-28", [900], "MPO")
    assert df["tournament"].iloc[0] == "Manual entry (Manual)"


def test_manual_rounds_flow_through_calculate_rating():
    base = pd.DataFrame(
        {
            "tournament": ["A"] * 4,
            "tournament_url": [None] * 4,
            "date": pd.to_datetime(["2026-06-01"] * 4),
            "tier": ["C"] * 4,
            "division": ["MPO"] * 4,
            "round": ["1", "2", "3", "4"],
            "rating": [900] * 4,
            "evaluated": ["Yes"] * 4,
            "used": ["Yes"] * 4,
        }
    )
    manual = build_manual_rounds("", "2026-11-28", [960, 960], "MPO")
    _, before, _, _ = calculate_rating(base)
    _, after, _, _ = calculate_rating(pd.concat([base, manual], ignore_index=True))
    assert before == 900
    assert after > before


def test_manual_summary_one_row_per_tournament():
    df = build_manual_rounds("X", "2026-11-28", [950, 950], "MPO")
    s = manual_summary(df)
    assert len(s) == 1
    assert s["rounds"].iloc[0] == 2
    assert s["avg_round_rating"].iloc[0] == 950
