from pathlib import Path

import pandas as pd

from tables import clean_expression, group_summary, load_expression, merge_metadata, to_long, validate_table

DATA = Path(__file__).resolve().parents[1] / "data"


def test_validate_visible():
    raw = load_expression(DATA / "expression_raw.csv")
    assert "duplicate sample ids: S01" in validate_table(raw)


def test_clean_log_visible():
    raw = load_expression(DATA / "expression_raw.csv")
    clean, log = clean_expression(raw)
    assert log == {"rows_in": 25, "rows_out": 23, "duplicates_removed": 1, "invalid_removed": 1, "missing_filled": 2}
    assert clean["sample"].is_unique


def test_input_not_modified_visible():
    raw = load_expression(DATA / "expression_raw.csv")
    snapshot = raw.copy()
    clean_expression(raw)
    pd.testing.assert_frame_equal(raw, snapshot)


def test_merge_visible():
    clean, _ = clean_expression(load_expression(DATA / "expression_raw.csv"))
    merged = merge_metadata(clean, pd.read_csv(DATA / "sample_metadata.csv"))
    assert len(merged) == 23 and "batch" in merged.columns


def test_summary_and_long_visible():
    df = pd.DataFrame({"sample": ["a", "b"], "gene_A": [1.0, 3.0], "condition": ["x", "x"]})
    assert group_summary(df, "condition", ["gene_A"]).loc[0, "gene_A_mean"] == 2.0
    assert len(to_long(df, ["sample"])) == 2
