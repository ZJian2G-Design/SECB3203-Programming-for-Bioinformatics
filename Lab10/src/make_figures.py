"""Week 11 - build the three QC report figures into results/ (run from the repo root)."""
import matplotlib

matplotlib.use("Agg")

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from plots import (
    plot_gc_histogram,
    plot_group_scatter,
    plot_qc_counts,
    save_figure,
)

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = ROOT / "results"
DPI = 150


def main() -> None:
    qc = pd.read_csv(DATA / "qc_records.csv")
    expr = pd.read_csv(DATA / "expression_ml.csv")

    fig, ax = plt.subplots()
    plot_gc_histogram(qc["gc_percent"], ax=ax)
    save_figure(fig, OUT / "gc_hist.png", dpi=DPI)
    plt.close(fig)

    fig, ax = plt.subplots()
    plot_group_scatter(expr, "gene_A", "gene_B", "condition", ax=ax)
    save_figure(fig, OUT / "group_scatter.png", dpi=DPI)
    plt.close(fig)

    passed = (qc["length"] >= 500) & (qc["n_count"] <= 10)
    counts = {"pass": int(passed.sum()), "flagged": int((~passed).sum())}
    fig, ax = plt.subplots()
    plot_qc_counts(counts, ax=ax)
    save_figure(fig, OUT / "qc_counts.png", dpi=DPI)
    plt.close(fig)


if __name__ == "__main__":
    main()
