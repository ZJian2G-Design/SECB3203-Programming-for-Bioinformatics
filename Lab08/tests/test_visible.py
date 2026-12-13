import numpy as np
import pytest

from arrays import cpm, log2p, top_variable, zscore_rows


def test_cpm_visible():
    x = np.array([[1, 3], [3, 1]])
    assert cpm(x) == pytest.approx(np.array([[250_000, 750_000], [750_000, 250_000]]))


def test_log2p_visible():
    assert log2p(np.array([0, 1, 3])) == pytest.approx([0.0, 1.0, 2.0])


def test_zscore_rows_visible():
    z = zscore_rows(np.array([[1.0, 2.0, 3.0], [5.0, 5.0, 5.0]]))
    assert z[0] == pytest.approx([-1.2247449, 0.0, 1.2247449])
    assert z[1].tolist() == [0.0, 0.0, 0.0]


def test_top_variable_visible():
    x = np.array([[1, 1, 1], [0, 10, 0], [1, 3, 5]])
    assert top_variable(x, 1).tolist() == [1]
