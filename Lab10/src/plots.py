"""Week 11 - honest, reusable figure functions (they accept and return an Axes)."""
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

BRAND = "#8A0D3C"


def _axes(ax):
    if ax is None:
        _, ax = plt.subplots()
    return ax


def plot_gc_histogram(values, ax=None):
    """Histogram of GC percentage values."""
    ax = _axes(ax)
    ax.hist(values, bins=10, color=BRAND)
    ax.set_xlabel("GC content (%)")
    ax.set_ylabel("Number of amplicons")
    ax.set_title("GC distribution of the amplicons")
    ax.yaxis.set_major_locator(MaxNLocator(integer=True))
    return ax


def plot_group_scatter(df, x: str, y: str, group: str, ax=None):
    """Scatter plot of two columns, one colour per group, with a legend."""
    ax = _axes(ax)
    for name, part in df.groupby(group):
        ax.scatter(part[x], part[y], label=str(name))
    ax.set_xlabel(x)
    ax.set_ylabel(y)
    ax.set_title(f"{x} against {y} by {group}")
    ax.legend(title=group)
    return ax


def plot_qc_counts(counts: dict[str, int], ax=None):
    """Bar chart of QC decisions; the y axis starts at zero."""
    ax = _axes(ax)
    ax.bar(list(counts.keys()), list(counts.values()), color=BRAND)
    ax.set_ylim(bottom=0)
    ax.set_ylabel("Number of records")
    ax.set_title("QC outcome: records that pass and records that are flagged")
    return ax


def save_figure(fig, path, dpi: int = 300) -> Path:
    """Save a figure, creating the parent folder, and return the path."""
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=dpi, bbox_inches="tight")
    return out