import argparse
import json
import os
import subprocess
import time

import pandas as pd
import requests

from config import ANALYSIS_DIR
from variants import all_variants, variant_key

HOST = os.getenv("SONAR_HOST_URL", "http://localhost:9000")
SCANNER_HOST = os.getenv("SONAR_SCANNER_HOST_URL", "http://host.docker.internal:9000")
TOKEN = os.getenv("SONAR_TOKEN", "")
PROFILE = os.getenv("SONAR_PYTHON_PROFILE", "Sonar way comprehensive")
SONAR_DIR = ANALYSIS_DIR / "sonar"
RAW_DIR = SONAR_DIR / "raw"
METRICS = [
    "ncloc", "sqale_index", "code_smells", "bugs", "cognitive_complexity",
    "complexity", "duplicated_lines", "duplicated_lines_density", "sqale_rating",
]
BEST_VALUES = {**{metric: 0.0 for metric in METRICS}, "sqale_rating": 1.0}


def api(path, **params):
    response = requests.get(f"{HOST}{path}", params=params, auth=(TOKEN, ""), timeout=60)
    response.raise_for_status()
    return response.json()


def post(path, **params):
    response = requests.post(f"{HOST}{path}", params=params, auth=(TOKEN, ""), timeout=60)
    response.raise_for_status()


def provision(project_key):
    if not api("/api/projects/search", projects=project_key)["components"]:
        post("/api/projects/create", project=project_key, name=project_key)
    post("/api/qualityprofiles/add_project", project=project_key, language="py", qualityProfile=PROFILE)


def scan(project_key, path):
    provision(project_key)
    command = [
        "docker", "run", "--rm", "--add-host=host.docker.internal:host-gateway",
        "-e", f"SONAR_HOST_URL={SCANNER_HOST}",
        "-e", f"SONAR_TOKEN={TOKEN}",
        "-v", f"{path.resolve()}:/usr/src",
        "sonarsource/sonar-scanner-cli",
        f"-Dsonar.projectKey={project_key}",
        "-Dsonar.sources=.",
        "-Dsonar.inclusions=**/*.py",
        "-Dsonar.python.version=3",
        "-Dsonar.scm.disabled=true",
    ]
    process = subprocess.run(command, capture_output=True, text=True)
    if process.returncode != 0:
        raise RuntimeError(process.stdout[-2000:] + process.stderr[-2000:])
    wait_for_processing(project_key)


def wait_for_processing(project_key, timeout=600):
    deadline = time.time() + timeout
    while time.time() < deadline:
        data = api("/api/ce/component", component=project_key)
        current = data.get("current", {}).get("status")
        if not data.get("queue") and current in ("SUCCESS", "FAILED", "CANCELED"):
            if current != "SUCCESS":
                raise RuntimeError(f"{project_key}: background task {current}")
            return
        time.sleep(3)
    raise TimeoutError(project_key)


def file_measures(project_key):
    rows, page = [], 1
    while True:
        data = api(
            "/api/measures/component_tree", component=project_key, qualifiers="FIL",
            metricKeys=",".join(METRICS), ps=500, p=page,
        )
        for component in data["components"]:
            row = {"task_id": component["name"].removesuffix(".py"), **BEST_VALUES}
            row.update({m["metric"]: float(m["value"]) for m in component["measures"] if "value" in m})
            rows.append(row)
        if page * 500 >= data["paging"]["total"]:
            return rows
        page += 1


def code_smells(project_key):
    rows, page = [], 1
    while True:
        data = api("/api/issues/search", componentKeys=project_key, types="CODE_SMELL", ps=500, p=page)
        for issue in data["issues"]:
            rows.append({
                "task_id": issue["component"].split(":")[-1].removesuffix(".py"),
                "rule": issue["rule"],
                "severity": issue.get("severity", ""),
                "effort": issue.get("effort", ""),
                "message": issue.get("message", ""),
            })
        if page * 500 >= data["paging"]["total"]:
            return rows
        page += 1


def analyse(variant):
    key = variant_key(variant)
    raw_file = RAW_DIR / f"{key}.json"
    if raw_file.exists():
        return json.loads(raw_file.read_text(encoding="utf-8"))
    project_key = f"ltd-{key}"
    scan(project_key, variant["path"])
    result = {"measures": file_measures(project_key), "issues": code_smells(project_key)}
    raw_file.parent.mkdir(parents=True, exist_ok=True)
    raw_file.write_text(json.dumps(result), encoding="utf-8")
    return result


def rule_names(rules):
    names = {}
    for rule in sorted(rules):
        try:
            names[rule] = api("/api/rules/show", key=rule)["rule"]["name"]
        except requests.HTTPError:
            names[rule] = ""
    return names


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", nargs="*", help="variant keys to analyse")
    args = parser.parse_args()

    measures, issues = [], []
    for variant in all_variants():
        key = variant_key(variant)
        if args.only and key not in args.only:
            continue
        print(f"analysing {key}")
        result = analyse(variant)
        meta = {k: variant[k] for k in ("stage", "prompt", "model", "run")}
        measures += [{**meta, **row} for row in result["measures"]]
        issues += [{**meta, **row} for row in result["issues"]]

    issues_frame = pd.DataFrame(issues)
    if not issues_frame.empty:
        issues_frame["rule_name"] = issues_frame["rule"].map(rule_names(issues_frame["rule"].unique()))
    SONAR_DIR.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(measures).to_csv(SONAR_DIR / "measures.csv", index=False)
    issues_frame.to_csv(SONAR_DIR / "issues.csv", index=False)
    print(f"saved {SONAR_DIR}")
