# AI USE LOG

- Course: SECB3203
- Assessment: Lab 10
- Student name: Seah Zhang Jian
- Matric no: A24CS0297
- Group ID: n/a
- AI level: 1
- Tools cited: Nous Research (2026). Hermes Agent. Retrieved 28 December 2026 from https://hermes-agent.nousresearch.com

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [/] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: 2026-12-28 23:30
- Tool: Nous Research (2026). Hermes Agent. Retrieved 28 December 2026 from https://hermes-agent.nousresearch.com
- Purpose: explain, hint
- Prompt: Explain Lab 10 matplotlib: how do I write a plotting function that accepts an optional ax and returns the Axes it drew on, how do I label a GC histogram honestly (x label with GC and %, y label what is counted, title), and why should a function never call plt.figure() or plt.show()?
- Output: Take ax=None and use the helper _axes(ax), which returns ax or creates one with plt.subplots(); draw with ax.hist(values, bins=10) and label with set_xlabel / set_ylabel / set_title; plt.figure() ignores the caller's figure so panels come out blank or overlapping, and plt.show() blocks a script or a test.
- Verified by: ran python -m pytest (4 visible tests passed); ran ruff check src; looked at results/gc_hist.png and changed the y ticks to integers.
- My change: Wrote plot_gc_histogram in src/plots.py with bins=10, the labels "GC content (%)" and "Number of amplicons", and an integer y tick locator (MaxNLocator(integer=True)) after seeing 0.5 ticks on my own figure.
- Used in: src/plots.py (plot_gc_histogram)

## Entry 2

- Date: 2026-12-28 23:38
- Tool: Nous Research (2026). Hermes Agent. Retrieved 28 December 2026 from https://hermes-agent.nousresearch.com
- Purpose: hint, review
- Prompt: How do I draw one scatter collection and one legend entry per group in matplotlib, make a bar chart whose y axis starts at zero even when the counts are 950-960, and save a figure at 150 dpi into a results folder that does not exist yet?
- Output: Loop with df.groupby(group) and call ax.scatter(part[x], part[y], label=str(name)) once per group, then ax.legend(); set the axis labels to the column names; ax.bar(keys, values) then ax.set_ylim(bottom=0); Path(path).parent.mkdir(parents=True, exist_ok=True) then fig.savefig(path, dpi=dpi, bbox_inches="tight").
- Verified by: pytest 4 passed; printed the bar heights, tick labels and y limits of plot_qc_counts({"pass": 950, "review": 960, "reject": 955}) (ylim 0 to 1008); checked the PNG dpi with PIL.
- My change: Wrote plot_group_scatter, plot_qc_counts and save_figure in src/plots.py; x and y labels are exactly the column names; save_figure returns a Path.
- Used in: src/plots.py (plot_group_scatter, plot_qc_counts, save_figure)

## Entry 3

- Date: 2026-12-28 23:47
- Tool: Nous Research (2026). Hermes Agent. Retrieved 28 December 2026 from https://hermes-agent.nousresearch.com
- Purpose: tests-plan, review
- Prompt: Plan my own tests for Lab 10 that inspect an Axes instead of the image, and tell me how to write src/make_figures.py so it sets the Agg backend, saves three PNGs at 150 dpi into results/ and exits with code 0.
- Output: Put matplotlib.use("Agg") before importing pyplot; close figures in a fixture; assert the returned object is the ax passed in, sum of patch heights == number of values, legend texts == group names, offsets == the table values, ylim[0] == 0, and use tmp_path plus PIL Image info["dpi"] for save_figure; the script should own each figure, use save_figure, then plt.close(fig).
- Verified by: pytest 9 passed (4 visible + 5 own), ruff check src "All checks passed!", python src/make_figures.py exit code 0 and results/ has the three PNGs at (150, 150) dpi.
- My change: Wrote tests/test_lab10_plots.py with five tests and src/make_figures.py; the pass rule is length >= 500 and n_count <= 10 (6 pass, 4 flagged: R02, R03, R07, R08) and the script uses paths relative to the repo root.
- Used in: tests/test_lab10_plots.py, src/make_figures.py, README.md
