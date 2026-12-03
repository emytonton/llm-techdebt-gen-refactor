import pandas as pd

from config import ANALYSIS_DIR, RESULTS_DIR

KEYS = ["stage", "prompt", "model", "run", "task_id"]
SOURCES = {
    "tests": ANALYSIS_DIR / "tests" / "tests.csv",
    "sonar": ANALYSIS_DIR / "sonar" / "measures.csv",
    "radon": ANALYSIS_DIR / "radon" / "radon.csv",
}


def consolidate():
    frames = {name: pd.read_csv(path) for name, path in SOURCES.items() if path.exists()}
    if not frames:
        raise SystemExit("no analysis results found, run the analysis scripts first")
    merged = None
    for frame in frames.values():
        merged = frame if merged is None else merged.merge(frame, on=KEYS, how="outer")
    if {"sqale_index", "ncloc"} <= set(merged.columns):
        merged["td_density"] = merged["sqale_index"] / merged["ncloc"].where(merged["ncloc"] > 0)
    return merged.sort_values(KEYS)


if __name__ == "__main__":
    metrics = consolidate()
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    out = RESULTS_DIR / "metrics.csv"
    metrics.to_csv(out, index=False)
    print(f"{len(metrics)} rows, saved {out}")
