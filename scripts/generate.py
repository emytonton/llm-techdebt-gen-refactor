import argparse

from config import GENERATED_DIR, MODELS, PROMPT_VARIANTS, PROMPTS_DIR, RUNS
from download_dataset import load_tasks
from pipeline import RAW_DIR, run_jobs


def build_jobs(models, prompt_variant, runs, limit):
    template = (PROMPTS_DIR / f"generation_{prompt_variant}.txt").read_text(encoding="utf-8")
    tasks = load_tasks()[:limit]
    jobs = []
    for model in models:
        for run in range(1, runs + 1):
            relative = f"{prompt_variant}/{model}/run{run}"
            for task in tasks:
                out = GENERATED_DIR / relative / f"{task['task_id']}.py"
                if out.exists():
                    continue
                jobs.append({
                    "model": model,
                    "prompt": template.format(skeleton=task["skeleton"]),
                    "out": out,
                    "raw": RAW_DIR / "generated" / relative / f"{task['task_id']}.md",
                })
    return jobs


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--models", nargs="+", default=list(MODELS), choices=list(MODELS))
    parser.add_argument("--prompt", default="simple", choices=PROMPT_VARIANTS)
    parser.add_argument("--runs", type=int, default=RUNS)
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()

    jobs = build_jobs(args.models, args.prompt, args.runs, args.limit)
    print(f"{len(jobs)} generations pending")
    run_jobs(jobs, args.workers)
