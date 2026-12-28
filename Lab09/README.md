# SECB3203 Lab 9 - Pandas

Student: Seah Zhang Jian, A24CS0297

## Setup
    py -3.13 -m venv .venv
    .venv\Scripts\python.exe -m pip install -r requirements.txt

## Run
    .venv\Scripts\python.exe -m pytest          # all tests
    .venv\Scripts\ruff.exe check src            # style check

## What is in this repository
- `src/tables.py` : load_expression, validate_table, clean_expression, merge_metadata, group_summary, to_long (my code)
- `data/` : synthetic expression_raw.csv, sample_metadata.csv and expression_ml.csv (read-only, never edit raw data)
- `tests/` : visible tests and my own tests (`test_lab09_tables.py`)
- `AI_USE_LOG.md` : my AI prompt log (or nil return)

## Notes

All data are synthetic.

### Cleaning log of expression_raw.csv

    {'rows_in': 25, 'rows_out': 23, 'duplicates_removed': 1, 'invalid_removed': 1, 'missing_filled': 2}

25 rows in. S01 appears twice: the first copy has gene_B blank and the second has gene_B = 2.1, so the
complete copy (8.2, 2.1, treated) is kept and one row is dropped. S11 has gene_A = -4.0, which is
impossible for an expression value, so that row is removed. S08 (gene_B typed "NA") and S14 (gene_B
blank) are then filled with the median of gene_B over the 21 rows that remain, 3.3. Before cleaning,
validate_table reports the same problems: duplicate sample ids: S01, gene_A: 1 negative values,
gene_B: 3 missing values and condition: 3 labels need normalising ("Treated", "TREATED" and
"control " with a trailing space).

### Why the order of the steps matters

Normalising comes first because "s01 " and "S01" are the same sample only after strip and upper-case;
deduplicating before normalising would leave both S01 rows in the table (duplicates_removed = 0) and
the empty gene_B would later be filled instead of replaced by the real 2.1. The median is computed
after the invalid rows are dropped: with S11 still in the table the gene_A median is 5.2 instead of
5.75, so a negative typing error would pull the fill value down. The log is the record the table
itself cannot show: 23 rows with no gaps looks the same whether 2 values were measured or imputed.

### Merging and summarising

merge_metadata uses how="left" so all 23 expression rows survive, and metadata rows for samples not
in the expression table (S11) are ignored. validate="one_to_one" makes a repeated metadata sample
raise pandas' MergeError instead of silently duplicating expression rows. group_summary gives
control gene_A mean 3.927 (n = 11) and treated gene_A mean 7.375 (n = 12); to_long turns the 23 x 2
gene columns into 46 rows.

### One thing I would ask the collaborator

Is S11's gene_A = -4.0 a typing mistake (an extra minus sign or a missing decimal point) or a failed
measurement, and which S01 copy is correct (blank or 2.1)? The cleaner cannot tell, and dropping or
keeping that row changes the treated mean.

### What the cleaned table cannot support

2 of the 46 gene cells (4.3%) were imputed with the median, there are only 23 samples of synthetic
data, and no batch correction has been applied, so the treated vs control difference describes this
table only and is not a statistical result.
