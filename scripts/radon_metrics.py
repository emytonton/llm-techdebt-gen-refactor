import pandas as pd
from radon.complexity import cc_visit
from radon.metrics import mi_visit
from radon.raw import analyze

from config import ANALYSIS_DIR
from variants import all_variants


def measure(code):
    try:
        blocks = cc_visit(code)
        raw = analyze(code)
        complexities = [block.complexity for block in blocks]
        return {
            "parse_error": False,
            "sloc": raw.sloc,
            "mi": mi_visit(code, multi=True),
            "cc_mean": sum(complexities) / len(complexities) if complexities else 0.0,
            "cc_max": max(complexities, default=0),
            "blocks": len(blocks),
        }
    except SyntaxError:
        return {"parse_error": True}


if __name__ == "__main__":
    rows = []
    for variant in all_variants():
        meta = {k: variant[k] for k in ("stage", "prompt", "model", "run")}
        for code_file in sorted(variant["path"].glob("*.py")):
            rows.append({**meta, "task_id": code_file.stem, **measure(code_file.read_text(encoding="utf-8"))})
    out = ANALYSIS_DIR / "radon" / "radon.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(out, index=False)
    print(f"{len(rows)} files, saved {out}")
