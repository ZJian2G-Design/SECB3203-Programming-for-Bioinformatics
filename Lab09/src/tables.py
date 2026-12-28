"""Weeks 9-10 - cleaning, validating, merging and summarising expression tables (pandas 3)."""
import pandas as pd

VALID_CONDITIONS = frozenset({"treated", "control"})


def _gene_columns(df: pd.DataFrame) -> list[str]:
    return [c for c in df.columns if str(c).startswith("gene_")]


def load_expression(path) -> pd.DataFrame:
    """Read an expression CSV. The file on disk is never modified."""
    return pd.read_csv(path)


def validate_table(df: pd.DataFrame) -> list[str]:
    """Return human-readable problems; an empty list means the table is clean."""
    problems: list[str] = []

    # 1. required columns first: without them nothing else can be checked
    missing = [c for c in ("sample", "condition") if c not in df.columns]
    for col in missing:
        problems.append(f"missing column: {col}")
    if missing:
        return problems

    # 2. duplicate sample ids, compared after strip and upper-case
    ids = df["sample"].astype(str).str.strip().str.upper()
    duplicates = sorted(set(ids[ids.duplicated()]))
    if duplicates:
        problems.append("duplicate sample ids: " + ", ".join(duplicates))

    # 3. per gene column, in column order: negative counts and missing values
    for gene in _gene_columns(df):
        values = pd.to_numeric(df[gene], errors="coerce")
        n_negative = int((values < 0).sum())
        n_missing = int(values.isna().sum())
        if n_negative:
            problems.append(f"{gene}: {n_negative} negative values")
        if n_missing:
            problems.append(f"{gene}: {n_missing} missing values")

    # 4. condition labels that change under strip + lower-case
    raw_labels = df["condition"].astype("string")
    labels = raw_labels.str.strip().str.lower()
    n_untidy = int((labels != raw_labels).fillna(False).sum())
    if n_untidy:
        problems.append(f"condition: {n_untidy} labels need normalising")

    # 5. any label that is not treated or control after normalising
    unknown = sorted(set(labels.dropna()) - VALID_CONDITIONS)
    if unknown:
        problems.append(f"condition: unknown labels {unknown}")

    return problems

def clean_expression(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, int]]:
    """Return (cleaned copy, log). The input is never modified.

    Order matters: normalise ids and labels, convert numbers, resolve
    duplicates (keep the most complete row, first on a tie), drop impossible
    rows (negative expression, unknown condition), then fill remaining gaps
    with the column median.
    """
    work = df.copy()
    rows_in = len(work)
    genes = _gene_columns(work)

    # step 1: normalise ids and labels (before looking for duplicates)
    work["sample"] = work["sample"].astype(str).str.strip().str.upper()
    work["condition"] = work["condition"].str.strip().str.lower()

    # step 2: convert gene columns to numbers ('NA' becomes NaN)
    for gene in genes:
        work[gene] = pd.to_numeric(work[gene], errors="coerce")

    # step 3: keep the row with the fewest missing genes, first one on a tie
    before = len(work)
    work["_missing_genes"] = work[genes].isna().sum(axis=1)
    work = work.sort_values("_missing_genes", kind="stable")
    work = work.drop_duplicates(subset="sample", keep="first")
    work = work.sort_index()
    duplicates_removed = before - len(work)

    # step 4: drop rows with a negative gene value or an unknown condition
    before = len(work)
    good_condition = work["condition"].isin(VALID_CONDITIONS)
    no_negative = ~(work[genes] < 0).any(axis=1)
    work = work.loc[good_condition & no_negative]
    invalid_removed = before - len(work)

    # step 5: fill the gaps with the median of the rows that remain
    missing_filled = 0
    for gene in genes:
        gap = work[gene].isna()
        n_gap = int(gap.sum())
        median = work[gene].median()
        if n_gap and pd.notna(median):
            work.loc[gap, gene] = median
            missing_filled += n_gap

    work = work.drop(columns="_missing_genes").reset_index(drop=True)
    log = {
        "rows_in": rows_in,
        "rows_out": len(work),
        "duplicates_removed": duplicates_removed,
        "invalid_removed": invalid_removed,
        "missing_filled": missing_filled,
    }
    return work, log


def merge_metadata(expr: pd.DataFrame, meta: pd.DataFrame) -> pd.DataFrame:
    """Attach metadata to expression rows (one row per sample on both sides).

    Raises:
        ValueError: if an expression sample has no metadata row.
    """
    missing = sorted(set(expr["sample"]) - set(meta["sample"]))
    if missing:
        raise ValueError("no metadata for samples: " + ", ".join(missing))

    return expr.merge(meta, on="sample", how="left", validate="one_to_one")



def group_summary(df: pd.DataFrame, by: str, cols: list[str]) -> pd.DataFrame:
    """Mean, standard deviation and count of each column per group."""
    summary = df.groupby(by)[cols].agg(["mean", "std", "count"])
    summary.columns = [f"{col}_{stat}" for col, stat in summary.columns]
    return summary.reset_index()


def to_long(df: pd.DataFrame, id_cols: list[str], value_name: str = "expression") -> pd.DataFrame:
    """Wide gene columns to a long table with columns gene and value_name."""
    genes = _gene_columns(df)
    return df.melt(id_vars=id_cols, value_vars=genes, var_name="gene", value_name=value_name)




