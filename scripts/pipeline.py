from concurrent.futures import ThreadPoolExecutor, as_completed

from config import OUTPUTS_DIR
from llm_client import complete, extract_code

RAW_DIR = OUTPUTS_DIR / "raw"


def run_jobs(jobs, workers):
    done, failed = 0, 0
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(_execute, job): job for job in jobs}
        for future in as_completed(futures):
            job = futures[future]
            try:
                future.result()
                done += 1
            except Exception as error:
                failed += 1
                print(f"FAILED {job['out']}: {error}")
    print(f"{done} done, {failed} failed")


def _execute(job):
    response = complete(job["model"], job["prompt"])
    job["raw"].parent.mkdir(parents=True, exist_ok=True)
    job["raw"].write_text(response, encoding="utf-8")
    job["out"].parent.mkdir(parents=True, exist_ok=True)
    job["out"].write_text(extract_code(response), encoding="utf-8")
