import json

import requests

from config import DATA_DIR, DATASET_FILE, REFERENCE_DIR

URL = "https://raw.githubusercontent.com/FudanSELab/ClassEval/master/data/ClassEval_data.json"


def load_tasks():
    return json.loads(DATASET_FILE.read_text(encoding="utf-8"))


def download():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    response = requests.get(URL, timeout=120)
    response.raise_for_status()
    DATASET_FILE.write_bytes(response.content)


def export_references(tasks):
    REFERENCE_DIR.mkdir(parents=True, exist_ok=True)
    for task in tasks:
        (REFERENCE_DIR / f"{task['task_id']}.py").write_text(task["solution_code"], encoding="utf-8")


if __name__ == "__main__":
    if not DATASET_FILE.exists():
        download()
    tasks = load_tasks()
    export_references(tasks)
    print(f"{len(tasks)} tasks, references in {REFERENCE_DIR}")
