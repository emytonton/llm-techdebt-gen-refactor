import argparse
import json
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pandas as pd

from config import ANALYSIS_DIR
from download_dataset import load_tasks
from variants import all_variants

RUNNER = """
import importlib, json, sys, unittest
names = [name.strip() for name in json.loads(sys.argv[1])]
try:
    module = importlib.import_module("task_module")
    suite = unittest.TestSuite(
        unittest.defaultTestLoader.loadTestsFromTestCase(getattr(module, name))
        for name in names if hasattr(module, name)
    )
    result = unittest.TextTestRunner(stream=open("unittest.log", "w"), verbosity=0).run(suite)
    report = {"tests": result.testsRun, "failures": len(result.failures), "errors": len(result.errors)}
except BaseException as error:
    report = {"tests": 0, "failures": 0, "errors": 0, "crash": type(error).__name__}
print("RESULT" + json.dumps(report))
"""


def run_task(code_file, task, timeout):
    with tempfile.TemporaryDirectory() as workdir:
        workdir = Path(workdir)
        code = code_file.read_text(encoding="utf-8")
        (workdir / "task_module.py").write_text(code + "\n\n" + task["test"], encoding="utf-8")
        (workdir / "runner.py").write_text(RUNNER, encoding="utf-8")
        try:
            process = subprocess.run(
                [sys.executable, "runner.py", json.dumps(task["test_classes"])],
                cwd=workdir, capture_output=True, text=True, timeout=timeout,
            )
            line = next((l for l in process.stdout.splitlines() if l.startswith("RESULT")), None)
            report = json.loads(line[6:]) if line else {"tests": 0, "failures": 0, "errors": 0, "crash": "NoResult"}
        except subprocess.TimeoutExpired:
            report = {"tests": 0, "failures": 0, "errors": 0, "crash": "Timeout"}
    report.setdefault("crash", "")
    passed = report["tests"] - report["failures"] - report["errors"]
    report["passed"] = passed
    report["pass_rate"] = passed / report["tests"] if report["tests"] else 0.0
    report["all_passed"] = report["tests"] > 0 and passed == report["tests"]
    return report


def evaluate(variants, timeout, workers):
    tasks = {task["task_id"]: task for task in load_tasks()}
    jobs = [
        (variant, code_file)
        for variant in variants
        for code_file in sorted(variant["path"].glob("*.py"))
        if code_file.stem in tasks
    ]

    def job(item):
        variant, code_file = item
        report = run_task(code_file, tasks[code_file.stem], timeout)
        meta = {k: variant[k] for k in ("stage", "prompt", "model", "run")}
        return {**meta, "task_id": code_file.stem, **report}

    with ThreadPoolExecutor(max_workers=workers) as pool:
        rows = list(pool.map(job, jobs))
    return pd.DataFrame(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--timeout", type=int, default=60)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()

    frame = evaluate(all_variants(), args.timeout, args.workers)
    out = ANALYSIS_DIR / "tests" / "tests.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(out, index=False)
    summary = frame.groupby(["stage", "prompt", "model"])["all_passed"].mean()
    print(summary.to_string())
    print(f"saved {out}")
