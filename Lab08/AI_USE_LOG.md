# AI USE LOG

- Course: SECB3203
- Assessment: Lab 8
- Student name: Seah Zhang Jian
- Matric no: A24CS0297
- Group ID: n/a
- AI level: 1
- Tools cited: Nous Research (2026). Hermes Agent. Retrieved 13 December 2026 from https://hermes-agent.nousresearch.com

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [/] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: 2026-12-13 22:20
- Tool: Nous Research (2026). Hermes Agent. Retrieved 13 December 2026 from https://hermes-agent.nousresearch.com
- Purpose: explain, hint
- Prompt: Explain Lab 8: for a (12, 6) genes x samples matrix, which axis do I sum along for counts per million, why do I need keepdims=True, and how do I get z-scores per gene while a constant row must not print a RuntimeWarning or give nan?
- Output: Sum along axis=0 for per-sample totals (shape (6,)) and axis=1 for per-gene mean/std (shape (12,)); keepdims=True makes those (1, 6) and (12, 1) so the broadcast is explicit; use np.divide(..., out=np.zeros_like(x), where=std > 0) for the zero-variance rows; population std is ddof=0.
- Verified by: ran python -m pytest and ruff check src in VS Code; checked cpm column sums equal 1,000,000 and that a constant row gives 0.0 with no warning.
- My change: Wrote the four functions in src/arrays.py using the axis/keepdims hints and the `where=` divide, added the ValueError guards for a zero-total sample, a negative value and a non-positive pseudocount, and used argsort(-variance, kind="stable") so ties keep row order.
- Used in: src/arrays.py (cpm, log2p, zscore_rows, top_variable)

## Entry 2

- Date: 2026-12-13 22:35
- Tool: Nous Research (2026). Hermes Agent. Retrieved 13 December 2026 from https://hermes-agent.nousresearch.com
- Purpose: tests-plan, review
- Prompt: Plan my own T5 tests for zscore_rows (a normal case, a non-square matrix, and the zero-variance row) and review why my raw-count top_variable ranking differs from the ranking after log2p(cpm(counts)).
- Output: Suggested a (2, 5) matrix with hand-checkable z-scores (-1.4142, -0.7071, 0, 0.7071, 1.4142), wrapping the constant-row call in warnings.catch_warnings() + simplefilter("error") to prove no warning, and explained that the raw ranking is driven by mean expression while log2p(cpm(...)) exposes the stress-driven fold change in gene_C.
- Verified by: pytest reports 11 passed, including my own file; ruff check src reports no issues.
- My change: Wrote tests/test_lab08_arrays.py with three zscore_rows tests plus extra tests for cpm, log2p and top_variable, and recorded the before/after ranking (gene_I raw, gene_C after normalisation) in README.md.
- Used in: tests/test_lab08_arrays.py, README.md (Notes)
