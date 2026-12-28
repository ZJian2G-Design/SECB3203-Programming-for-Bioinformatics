# AI USE LOG

- Course: SECB3203
- Assessment: Lab 9
- Student name: Seah Zhang Jian
- Matric no: A24CS0297
- Group ID: n/a
- AI level: 1
- Tools cited: Nous Research (2026). Hermes Agent. Retrieved 28 December 2026 from https://hermes-agent.nousresearch.com

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [/] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: 2026-12-28 22:45
- Tool: Nous Research (2026). Hermes Agent. Retrieved 28 December 2026 from https://hermes-agent.nousresearch.com
- Purpose: explain, hint
- Prompt: Explain Lab 9 for pandas: how do I report problems in a hand-typed expression table (duplicate sample ids after strip and upper-case, negative and missing gene values per gene_ column, condition labels that need normalising), and why must clean_expression normalise labels before drop_duplicates and compute the median fill only after the invalid rows are dropped?
- Output: Duplicate ids are found by comparing the sample column after .str.strip().str.upper(); gene columns go through pd.to_numeric(errors="coerce") so "NA" becomes NaN and can be counted with isna(); normalise before drop_duplicates because "S01" and "s01 " are the same sample; the median must come from the remaining rows because a negative value would pull it down.
- Verified by: ran python -m pytest and ruff check src in VS Code; printed validate_table(load_expression("data/expression_raw.csv")) and compared each message with the raw CSV by hand; checked the log against the brief (25 rows in, 23 out, 1 duplicate, 1 invalid, 2 filled).
- My change: Wrote load_expression, validate_table and clean_expression in src/tables.py using the hints, kept the exact message wording from the brief, used .loc for the boolean filter, sorted by a temporary "_missing_genes" count before drop_duplicates so the most complete S01 row is kept, and dropped that helper column before returning.
- Used in: src/tables.py (load_expression, validate_table, clean_expression)

## Entry 2

- Date: 2026-12-28 22:58
- Tool: Nous Research (2026). Hermes Agent. Retrieved 28 December 2026 from https://hermes-agent.nousresearch.com
- Purpose: hint, review
- Prompt: How do I merge the cleaned expression table with sample_metadata.csv so every expression row stays in order, raise ValueError when a sample has no metadata, and make a duplicate metadata row fail loudly? Also how do I flatten the MultiIndex columns from groupby().agg(['mean','std','count']) and melt only the gene_ columns?
- Output: Use expr.merge(meta, on="sample", how="left", validate="one_to_one") after checking set(expr["sample"]) - set(meta["sample"]); validate="one_to_one" raises pandas' MergeError when a key repeats; flatten with [f"{col}_{stat}" for col, stat in summary.columns] then reset_index(); melt with id_vars, value_vars=_gene_columns(df), var_name="gene", value_name=value_name.
- Verified by: pytest 5 passed on the visible tests; printed group_summary(merged, "condition", ["gene_A", "gene_B"]) and to_long(merged, ["sample", "condition"]) and checked the counts (11 control, 12 treated; 46 rows).
- My change: Wrote merge_metadata, group_summary and to_long in src/tables.py; checked the missing-sample check with a fake S99 row before trusting the merge.
- Used in: src/tables.py (merge_metadata, group_summary, to_long)

## Entry 3

- Date: 2026-12-28 23:05
- Tool: Nous Research (2026). Hermes Agent. Retrieved 28 December 2026 from https://hermes-agent.nousresearch.com
- Purpose: tests-plan, review
- Prompt: Plan my own tests for clean_expression: one that proves the input DataFrame is not modified, one with a small hand-checkable table for the log and the median fill, one where normalising changes whether two rows are duplicates, and one for cleaning an already clean table.
- Output: Copy the input and compare after the call with pd.testing.assert_frame_equal(raw, snapshot); use a 5-row table with one tie duplicate, one negative row, one "NA" and one empty string so every log key is non-zero; make "s01" and "S01" the same sample to show normalise-before-dedup; re-run clean_expression on the cleaned table for the idempotent case.
- Verified by: pytest 10 passed (5 visible + 5 own) in VS Code; checked the 5-row table's expected numbers by hand (gene_A filled with 3.0, gene_B with 4.0).
- My change: Wrote tests/test_lab09_tables.py with five tests (four on clean_expression and one on merge_metadata), and wrote the cleaning log and the collaborator question in README.md.
- Used in: tests/test_lab09_tables.py, README.md
