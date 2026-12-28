# SECB3203 Lab 10 - Visualization

Student: Seah Zhang Jian, A24CS0297

## Setup
    py -3.13 -m venv .venv
    .venv\Scripts\python.exe -m pip install -r requirements.txt

## Run
    .venv\Scripts\python.exe -m pytest              # all tests
    .venv\Scripts\ruff.exe check src                # style check
    .venv\Scripts\python.exe src\make_figures.py    # writes results/*.png

## What is in this repository
- `src/plots.py` : plot_gc_histogram, plot_group_scatter, plot_qc_counts, save_figure (my code)
- `src/make_figures.py` : my script that makes the report figures into `results/`
- `data/` : synthetic qc_records.csv and expression_ml.csv
- `tests/` : visible tests and my own tests (`test_lab10_plots.py`)
- `AI_USE_LOG.md` : my AI prompt log (or nil return)

## Notes

All data are synthetic. Every figure function takes an optional `ax` and returns the Axes it drew
on, so `make_figures.py` owns each figure and closes it, and the tests can inspect title, labels,
bar heights and y limits without opening a window (Agg backend).

### One thing I changed after looking at my own figure

The first `results/gc_hist.png` had y-axis ticks at 0.0, 0.5, 1.0, 1.5 ...: half an amplicon does
not exist, and it made the 10-record histogram look smoother than it is. I fixed it in
`plot_gc_histogram` with `ax.yaxis.set_major_locator(MaxNLocator(integer=True))`, so the ticks are
whole counts (0, 1, 2, 3).

### Report figures

- `results/gc_hist.png` : GC percent of all 10 records with 10 bins; bar heights are
  1, 0, 1, 1, 2, 1, 1, 0, 0, 3. The tallest bar is 3 records around 68-72% GC. With 10 records a
  bar of height 1-3 is one or two amplicons, not a distribution.
- `results/group_scatter.png` : gene_A against gene_B by condition, 50 control and 70 treated.
  Treated points sit more to the lower right (higher gene_A, lower gene_B) but the two groups
  overlap between gene_A 4-6.5, so the plot shows a tendency, not a clean separation.
- `results/qc_counts.png` : pass = length >= 500 and n_count <= 10 gives 6 records (R04 with
  length 500 and n_count 10 is just inside), flagged gives 4 (R02, R03, R07, R08). The y axis
  starts at 0, so the 6:4 ratio is in proportion to the bars.

### The bar chart rule

`plot_qc_counts` draws bars from 0 and calls `ax.set_ylim(bottom=0)`. Without it a chart of 950,
960, 955 could start at 900 and make a 1% difference look like a collapse. With the bottom fixed
at 0 the top is left to matplotlib (it ends at 1008 for those counts).

### What the figures cannot support

Ten records, synthetic data, and one threshold (length >= 500, n_count <= 10) chosen for this
exercise. Move the threshold and the pass/flagged counts move, and ten points are too few to read
a distribution shape as biology.
