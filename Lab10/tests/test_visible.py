import matplotlib
import pandas as pd
import pytest

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from plots import plot_gc_histogram, plot_group_scatter, plot_qc_counts, save_figure  # noqa: E402


@pytest.fixture(autouse=True)
def _close_figures():
    yield
    plt.close("all")


def test_histogram_visible():
    fig, ax = plt.subplots()
    out = plot_gc_histogram([40, 50, 50, 60], ax=ax)
    assert out is ax and "GC" in ax.get_xlabel() and ax.get_ylabel() and ax.get_title()


def test_scatter_visible():
    df = pd.DataFrame({"a": [1, 2, 3, 4], "b": [4, 3, 2, 1], "g": ["x", "x", "y", "y"]})
    ax = plot_group_scatter(df, "a", "b", "g")
    assert len(ax.collections) == 2 and ax.get_legend() is not None


def test_bar_chart_visible():
    ax = plot_qc_counts({"pass": 4, "review": 4, "reject": 2})
    assert [p.get_height() for p in ax.patches] == [4, 4, 2]
    assert ax.get_ylim()[0] == 0


def test_save_figure_visible(tmp_path):
    fig, _ = plt.subplots()
    path = save_figure(fig, tmp_path / "new_folder" / "fig.png", dpi=50)
    assert path.exists()
