"""My own tests for Lab 8 - arrays.py (T5)."""
import warnings

import numpy as np
import pytest

from arrays import cpm, log2p, top_variable, zscore_rows


def test_zscore_rows_normal_case_is_mean_zero_std_one() -> None:
    """A plain cases: every row comes out mean 0 and population std 1."""
    z = zscore_rows(np.array([[1.0, 2.0, 3.0], [5.0, 5.0, 5.0]]))
    assert z[0] == pytest.approx([-1.2247449, 0.0, 1.2247449])
    assert z[0].mean() == pytest.approx(0.0, abs=1e-12)
    assert z[0].std() == pytest.approx(1.0)
    assert z.dtype == np.float64


def test_zscore_rows_non_square_matrix_standardises_along_axis_1() -> None:
    """A (2, 5) matrix: rows are genes, so the std must be taken across columns."""
    x = np.array([[0.0, 2.0, 4.0, 6.0, 8.0], [10.0, 10.0, 10.0, 10.0, 10.0]])
    z = zscore_rows(x)
    assert z.shape == x.shape == (2, 5)
    # row 0: mean 4, population std sqrt(8) = 2.8284271
    assert z[0] == pytest.approx([-1.4142136, -0.7071068, 0.0, 0.7071068, 1.4142136])
    assert np.allclose(z.mean(axis=1), 0.0)
    assert np.allclose(z.std(axis=1), [1.0, 0.0])


def test_zscore_rows_zero_variance_row_is_zero_without_warning() -> None:
    """A constant row gives 0.0 (not nan/inf) and NumPy must stay quiet."""
    x = np.array([[7.0, 7.0, 7.0, 7.0], [1.0, 2.0, 3.0, 4.0]])
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        z = zscore_rows(x)
    assert z[0].tolist() == [0.0, 0.0, 0.0, 0.0]
    assert np.isfinite(z).all()
    assert z[1].std() == pytest.approx(1.0)


def test_cpm_scales_per_sample_and_leaves_input_alone() -> None:
    """Columns with different library sizes both sum to one million."""
    counts = np.array([[10, 100], [30, 300], [60, 600]])  # totals 100 and 1000
    original = counts.copy()
    out = cpm(counts)
    assert out.dtype == np.float64
    assert out.sum(axis=0) == pytest.approx([1_000_000, 1_000_000])
    assert out[0] == pytest.approx([100_000, 100_000])
    assert np.array_equal(counts, original)


def test_cpm_and_log2p_reject_bad_input() -> None:
    """A zero-total sample and negative values are errors, not silent nan."""
    with pytest.raises(ValueError):
        cpm(np.array([[0, 4], [0, 6]]))
    with pytest.raises(ValueError):
        log2p(np.array([1.0, -2.0]))
    with pytest.raises(ValueError):
        log2p(np.array([1.0, 2.0]), pseudocount=0)
    assert log2p(np.array([0, 1, 3])).shape == (3,)


def test_top_variable_order_ties_and_n_larger_than_rows() -> None:
    """Largest variance first, ties keep row order, and n > rows returns all rows."""
    x = np.array([[1, 1, 1, 1], [0, 10, 0, 10], [0, 5, 0, 5], [2, 2, 2, 3]])
    assert top_variable(x, 2).tolist() == [1, 2]
    assert top_variable(x, 99).tolist() == [1, 2, 3, 0]
    assert top_variable(x, 2).dtype.kind == "i"


def test_top_variable_on_count_matrix_puts_gene_c_first_after_normalisation() -> None:
    """Raw counts are dominated by library size; log2p(cpm(...)) ranks gene_C first."""
    counts = np.genfromtxt(
        "data/counts_matrix.csv", delimiter=",", skip_header=1, usecols=range(1, 7)
    )
    raw_first = int(top_variable(counts, 1)[0])
    log_first = int(top_variable(log2p(cpm(counts)), 1)[0])
    assert counts.shape == (12, 6)
    assert raw_first != log_first
    assert log_first == 2  # gene_C, the stress-responsive gene
