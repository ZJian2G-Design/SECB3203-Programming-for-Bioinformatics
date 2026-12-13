"""Week 9 - NumPy for a genes x samples count matrix."""
import numpy as np


def cpm(counts: np.ndarray) -> np.ndarray:
    """Counts per million, computed per sample (column)."""
    x = np.asarray(counts, dtype=float)
    totals = x.sum(axis=0, keepdims=True)
    if np.any(totals == 0):
        raise ValueError("every sample must have a non-zero total count")
    return x / totals * 1_000_000.0


def log2p(x: np.ndarray, pseudocount: float = 1.0) -> np.ndarray:
    """log2(x + pseudocount); the pseudocount avoids log2(0)."""
    x = np.asarray(x, dtype=float)
    if pseudocount <= 0:
        raise ValueError("pseudocount must be positive")
    if np.any(x < 0):
        raise ValueError("x must not contain negative values")
    return np.log2(x + pseudocount)


def zscore_rows(x: np.ndarray) -> np.ndarray:
    """Standardise each row (gene) to mean 0 and standard deviation 1.

    Uses the population standard deviation. Rows with zero variance become 0.0.
    """
    x = np.asarray(x, dtype=float)
    centred = x - x.mean(axis=1, keepdims=True)
    std = x.std(axis=1, keepdims=True)
    return np.divide(centred, std, out=np.zeros_like(centred), where=std > 0)


def top_variable(x: np.ndarray, n: int) -> np.ndarray:
    """Indices of the n rows with the highest variance, most variable first."""
    x = np.asarray(x, dtype=float)
    variance = x.var(axis=1)
    order = np.argsort(-variance, kind="stable")
    k = max(0, min(int(n), order.size))
    return order[:k].astype(int)
