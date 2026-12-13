# SECB3203 Lab 8 - NumPy

Student: Seah Zhang Jian, A24CS0297

## Setup
    py -3.13 -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt

## Run
    python -m pytest                 # all tests
    ruff check src                   # style check

## What is in this repository
- `src/arrays.py` : cpm, log2p, zscore_rows, top_variable (my code, no loops)
- `data/counts_matrix.csv` : synthetic 12 genes x 6 samples count matrix (S01-S03 control, S04-S06 stressed)
- `tests/` : visible tests and my own tests (`test_lab08_arrays.py`)
- `AI_USE_LOG.md` : my AI prompt log (or nil return)

## Notes

### Which axis, and why keepdims=True
The matrix is genes in rows, samples in columns, shape (12, 6). A per-sample quantity
(library size, cpm) is therefore summed along `axis=0`, giving one number per column;
a per-gene quantity (mean, std, variance) is taken along `axis=1`, giving one number per row.

`counts.sum(axis=0)` has shape `(6,)`, and `counts / counts.sum(axis=0)` gives `(12, 6) / (6,)`
which NumPy reads as dividing the LAST axis by a length-6 vector - it happens to work here only
because the matrix is 12x6 and 6 == 6. With `keepdims=True` the divisor has shape `(1, 6)`, so the
broadcast is against the columns by construction and would still be correct for any number of
genes. That is why every function here uses `keepdims=True`.

### Most variable gene, before and after normalisation
Ran `top_variable` on the raw counts and on `log2p(cpm(counts))` (population variance, ddof=0):

- Raw counts: `gene_I` is most variable (variance 22,987.8), then gene_B (21,359.6), gene_C (20,896.6).
- After `log2p(cpm(counts))`: `gene_C` is most variable by a wide margin (variance 0.8701 versus
  0.0328 for the next gene, gene_A).

`gene_C` is the gene whose rank moves up: 3rd on raw counts, 1st after normalisation, because its
counts sit on a low baseline in S01-S03 (67-133) and jump in S04-S06 (315-455), i.e. it is the
stress-responsive gene. On raw counts its variance is inflated by the same library-size and
mean-count effect that makes any highly expressed gene look variable, so the raw ranking is driven
by mean expression (gene_I, gene_B, gene_C are simply the highest-count genes). After cpm removes
the library size and log2p puts the genes on a comparable multiplicative scale, gene_C's
stress-driven fold change dominates instead.

### Zero-variance rows
`x.std(axis=1, keepdims=True)` gives 0 for a constant row, and dividing by it would emit a
`RuntimeWarning` and produce `nan`. `zscore_rows` uses
`np.divide(centred, std, out=np.zeros_like(centred), where=std > 0)`, so those rows are 0.0 and
no warning is raised (`test_zscore_rows_zero_variance_row_is_zero_without_warning` asserts this by
turning warnings into errors).

### Why a non-square test
With 12 genes x 6 samples a wrong axis sometimes still broadcasts and silently gives the right
shape, so an axis mistake can pass unnoticed on a square matrix. The (2, 5) test in
`test_lab08_arrays.py` checks the actual values, which only come out right if the standardisation
is done per row.
