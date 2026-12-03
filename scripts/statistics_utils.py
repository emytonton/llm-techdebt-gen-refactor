import numpy as np
from scipy.stats import wilcoxon


def cliffs_delta(x, y):
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    if len(x) == 0 or len(y) == 0:
        return float("nan")
    greater = (x[:, None] > y[None, :]).sum()
    smaller = (x[:, None] < y[None, :]).sum()
    return (greater - smaller) / (len(x) * len(y))


def magnitude(delta):
    size = abs(delta)
    if np.isnan(size):
        return ""
    if size < 0.147:
        return "negligible"
    if size < 0.33:
        return "small"
    if size < 0.474:
        return "medium"
    return "large"


def paired_test(treatment, control):
    differences = np.asarray(treatment, dtype=float) - np.asarray(control, dtype=float)
    if len(differences) < 2 or np.allclose(differences, 0):
        return float("nan"), float("nan")
    result = wilcoxon(treatment, control)
    return float(result.statistic), float(result.pvalue)
