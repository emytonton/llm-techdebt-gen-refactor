import argparse

from config import GENERATED_DIR, MODELS, PROMPT_VARIANTS, PROMPTS_DIR, REFACTORED_DIR
from pipeline import RAW_DIR, run_jobs


def build_jobs(models, prompt_variant):
    template = (PROMPTS_DIR / "refactoring.txt").read_text(encoding="utf-8")
    jobs = []
    for model in models:
        source_root = GENERATED_DIR / prompt_variant / model
        for source in sorted(source_root.glob("run*/*.py")):
            relative = source.relative_to(GENERATED_DIR)
            out = REFACTORED_DIR / relative
            if out.exists():
                continue
            jobs.append({
                "model": model,
                "prompt": template.format(code=source.read_text(encoding="utf-8")),
                "out": out,
                "raw": (RAW_DIR / "refactored" / relative).with_suffix(".md"),
            })
    return jobs


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--models", nargs="+", default=list(MODELS), choices=list(MODELS))
    parser.add_argument("--prompt", default="simple", choices=PROMPT_VARIANTS)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()

    jobs = build_jobs(args.models, args.prompt)
    print(f"{len(jobs)} refactorings pending")
    run_jobs(jobs, args.workers)
