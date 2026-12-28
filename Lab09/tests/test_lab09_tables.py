"""My own tests for Lab 9 (clean_expression, merge_metadata)."""
from pathlib import Path

import pandas as pd
import pytest

from tables import clean_expression, load_expression, merge_metadata

DATA = Path(__file__).resolve().parents[1] / "data"


def test_clean_expression_does_not_modify_input():
    raw = load_expression(DATA / "expression_raw.csv")
    snapshot = raw.copy()
    clean, log = clean_expression(raw)
    pd.testing.assert_frame_equal(raw, snapshot)
    assert log["rows_in"] == 25 and log["rows_out"] == 23


def test_clean_expression_log_and_median_fill_on_small_table():
    raw = pd.DataFrame({
        "sample": ["s1", "S1 ", "s2", "s3", "s4"],
        "gene_A": ["1.0", "3.0", "NA", "-2.0", "5.0"],
        "gene_B": [2.0, 4.0, 6.0, 1.0, ""],
        "condition": ["Treated", "treated", "Control", "treated", "control "],
    })
    clean, log = clean_expression(raw)

    expected = pd.DataFrame({
        "sample": ["S1", "S2", "S4"],
        "gene_A": [1.0, 3.0, 5.0],
        "gene_B": [2.0, 6.0, 4.0],
        "condition": ["treated", "control", "control"],
    })
    pd.testing.assert_frame_equal(clean, expected)
    assert log == {"rows_in": 5, "rows_out": 3, "duplicates_removed": 1,
                   "invalid_removed": 1, "missing_filled": 2}


def test_clean_expression_normalises_before_deduplication():
    raw = pd.DataFrame({
        "sample": ["s01", "S01", "s02"],
        "gene_A": [1.0, 2.0, 3.0],
        "gene_B": [float("nan"), 5.0, 6.0],
        "condition": ["treated", "TREATED", "control"],
    })
    clean, log = clean_expression(raw)

    assert log["duplicates_removed"] == 1
    assert clean["sample"].tolist() == ["S01", "S02"]
    assert clean["gene_A"].tolist() == [2.0, 3.0]
    assert log["missing_filled"] == 0


def test_clean_expression_is_idempotent_on_clean_data():
    clean, _ = clean_expression(load_expression(DATA / "expression_raw.csv"))
    again, log = clean_expression(clean)
    pd.testing.assert_frame_equal(again, clean)
    assert log == {"rows_in": 23, "rows_out": 23, "duplicates_removed": 0,
                   "invalid_removed": 0, "missing_filled": 0}


def test_merge_metadata_lists_samples_without_metadata():
    expr = pd.DataFrame({"sample": ["S01", "S99"], "gene_A": [1.0, 2.0],
                         "condition": ["treated", "control"]})
    meta = pd.DataFrame({"sample": ["S01"], "batch": ["B1"]})
    with pytest.raises(ValueError, match="S99"):
        merge_metadata(expr, meta)