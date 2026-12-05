import ast

import pandas as pd
from radon.complexity import cc_visit
from radon.metrics import mi_visit
from radon.raw import analyze

from config import ANALYSIS_DIR
from variants import all_variants


def strip_docstrings(code):
    """Remove module, class and function docstrings, keeping the code valid.

    ClassEval reference solutions have no docstrings, while generated code keeps
    the ones from the task skeleton. With multi=True, radon counts docstrings as
    comment lines, which raises the MI, so mi_nodoc measures the MI without them.
    """
    tree = ast.parse(code)
    spans = []
    for node in ast.walk(tree):
        if not isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        body = node.body
        if not body or not isinstance(body[0], ast.Expr):
            continue
        value = body[0].value
        if not (isinstance(value, ast.Constant) and isinstance(value.value, str)):
            continue
        first, last = body[0].lineno, body[0].end_lineno
        if not isinstance(node, ast.Module) and first == node.lineno:
            continue  # one-line definition, docstring shares the line with the header
        spans.append((first, last, body[0].col_offset, len(body) == 1))
    lines = code.splitlines()
    for first, last, indent, only_statement in sorted(spans, reverse=True):
        replacement = [" " * indent + "pass"] if only_statement else []
        lines[first - 1:last] = replacement
    return "\n".join(lines) + "\n"


def measure(code):
    try:
        blocks = cc_visit(code)
        raw = analyze(code)
        complexities = [block.complexity for block in blocks]
        return {
            "parse_error": False,
            "sloc": raw.sloc,
            "mi": mi_visit(code, multi=True),
            "mi_nodoc": mi_visit(strip_docstrings(code), multi=True),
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
