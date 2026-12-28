"""My own tests for Lab 10: inspect the Axes that each figure function returns."""
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
import pytest
from PIL import Image
from plots import (
    plot_gc_histogram,
    plot_group_scatter,
    plot_qc_counts,
    save_figure,
)


@pytest.fixture(autouse=True)
def _close_figures():
    yield
    plt.close("all")


def test_histogram_uses_given_axes_and_counts_every_value():
    fig, ax = plt.subplots()
    values = [40.0, 45.0, 50.0, 50.0, 60.0, 70.0]
    out = plot_gc_histogram(values, ax=ax)

    assert out is ax
    assert len(plt.get_fignums()) == 1  # no extra figure was created
    assert sum(p.get_height() for p in ax.patches) == len(values)
    assert "GC" in ax.get_xlabel() and "%" in ax.get_xlabel()
    assert ax.get_ylabel() and ax.get_title()


def test_scatter_one_collection_per_group_with_legend_and_data():
    df = pd.DataFrame({
        "a": [1.0, 2.0, 3.0, 4.0],
        "b": [4.0, 3.0, 2.0, 1.0],
        "g": ["x", "x", "y", "y"],
    })
    ax = plot_group_scatter(df, "a", "b", "g")

    assert len(ax.collections) == 2
    assert ax.get_xlabel() == "a" and ax.get_ylabel() == "b"
    names = [t.get_text() for t in ax.get_legend().get_texts()]
    assert names == ["x", "y"]
    points = sorted(tuple(p) for c in ax.collections for p in c.get_offsets())
    assert points == sorted(zip(df["a"], df["b"]))
    colours = [tuple(c.get_facecolor()[0]) for c in ax.collections]
    assert colours[0] != colours[1]


def test_qc_counts_y_axis_starts_at_zero_for_close_counts():
    counts = {"pass": 950, "review": 960, "reject": 955}
    ax = plot_qc_counts(counts)

    assert [p.get_height() for p in ax.patches] == [950, 960, 955]
    assert [t.get_text() for t in ax.get_xticklabels()] == ["pass", "review", "reject"]
    assert ax.get_ylim()[0] == 0
    assert ax.get_ylim()[1] > 960
    assert ax.get_ylabel() and ax.get_title()


def test_save_figure_creates_folder_and_records_the_dpi(tmp_path):
    fig, ax = plt.subplots()
    ax.plot([0, 1], [0, 1])
    out = save_figure(fig, tmp_path / "new_folder" / "fig.png", dpi=200)

    assert out.exists() and out.suffix == ".png"
    with Image.open(out) as img:
        assert img.info["dpi"][0] == pytest.approx(200, abs=1)


def test_save_figure_higher_dpi_gives_more_pixels(tmp_path):
    sizes = {}
    for dpi in (50, 200):
        fig, ax = plt.subplots(figsize=(3, 2))
        ax.plot([0, 1], [0, 1])
        out = save_figure(fig, tmp_path / f"fig_{dpi}.png", dpi=dpi)
        plt.close(fig)
        with Image.open(out) as img:
            sizes[dpi] = img.size

    assert sizes[200][0] == pytest.approx(4 * sizes[50][0], rel=0.05)
    assert sizes[200][1] == pytest.approx(4 * sizes[50][1], rel=0.05)