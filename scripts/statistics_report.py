import warnings
import argparse

import pandas as pd
import scikit_posthocs as sp
from scipy.stats import kruskal

from config import ANALYSIS_DIR, RESULTS_DIR
from statistics_utils import cliffs_delta, holm, magnitude, paired_test

METRICS = ["td_density", "sqale_index", "code_smells", "cognitive_complexity", "duplicated_lines", "mi", "mi_nodoc", "cc_mean"]
TABLES_DIR = RESULTS_DIR / "tables"

warnings.filterwarnings("ignore", category=RuntimeWarning)


def load(all_tasks):
    metrics = pd.read_csv(RESULTS_DIR / "metrics.csv")
    if not all_tasks and "all_passed" in metrics:
        reference = metrics[(metrics.stage == "reference") & (metrics.all_passed == True)]
        metrics = metrics[metrics.task_id.isin(reference.task_id)]
    return metrics


def per_task(metrics, stage, prompt, model):
    subset = metrics[(metrics.stage == stage) & (metrics.prompt == prompt) & (metrics.model == model)]
    return subset.groupby("task_id")[[m for m in METRICS if m in subset]].median()


def compare(metrics, treatment, control, label):
    rows = []
    for model in sorted(metrics.loc[metrics.stage == treatment[0], "model"].unique()):
        left = per_task(metrics, treatment[0], treatment[1], model)
        right = per_task(metrics, *control) if control[2] else per_task(metrics, control[0], control[1], model)
        for metric in left.columns.intersection(right.columns):
            pairs = pd.concat([left[metric], right[metric]], axis=1, keys=["t", "c"]).dropna()
            statistic, p_value = paired_test(pairs.t, pairs.c)
            delta = cliffs_delta(pairs.t, pairs.c)
            rows.append({
                "comparison": label, "model": model, "metric": metric, "n": len(pairs),
                "median_treatment": pairs.t.median(), "median_control": pairs.c.median(),
                "wilcoxon_w": statistic, "p_value": p_value,
                "cliffs_delta": delta, "effect": magnitude(delta),
            })
    table = pd.DataFrame(rows)
    if not table.empty:
        # Holm correction within each family: one comparison, one model, all metrics.
        table["p_holm"] = table.groupby("model")["p_value"].transform(lambda p: holm(p.values))
    return table


def between_models(metrics):
    generated = metrics[(metrics.stage == "generated") & (metrics.prompt == "simple")]
    medians = generated.groupby(["model", "task_id"])[[m for m in METRICS if m in generated]].median().reset_index()
    rows, posthoc = [], []
    for metric in medians.columns.drop(["model", "task_id"]):
        groups = [g[metric].dropna() for _, g in medians.groupby("model")]
        if len(groups) < 2 or any(len(g) == 0 for g in groups):
            continue
        statistic, p_value = kruskal(*groups)
        rows.append({"metric": metric, "kruskal_h": statistic, "p_value": p_value})
        dunn = sp.posthoc_dunn(medians.dropna(subset=[metric]), val_col=metric, group_col="model", p_adjust="holm")
        posthoc.append(dunn.stack().rename("p_value").reset_index().assign(metric=metric))
    return pd.DataFrame(rows), (pd.concat(posthoc) if posthoc else pd.DataFrame())


def correctness(metrics):
    if "all_passed" not in metrics:
        return pd.DataFrame()
    return metrics.groupby(["stage", "prompt", "model"]).agg(
        files=("task_id", "count"), pass_at_1=("all_passed", "mean"), mean_pass_rate=("pass_rate", "mean"),
    ).reset_index()


def behaviour_preservation(metrics):
    if "all_passed" not in metrics:
        return pd.DataFrame()
    keys = ["prompt", "model", "run", "task_id"]
    generated = metrics[metrics.stage == "generated"].set_index(keys)["all_passed"]
    refactored = metrics[metrics.stage == "refactored"].set_index(keys)["all_passed"]
    joined = pd.concat([generated, refactored], axis=1, keys=["before", "after"]).dropna()
    joined = joined.astype(bool).reset_index()
    return joined.groupby(["prompt", "model"]).apply(lambda g: pd.Series({
        "pairs": len(g),
        "passing_before": int(g.before.sum()),
        "preserved": int((g.before & g.after).sum()),
        "broken": int((g.before & ~g.after).sum()),
        "fixed": int((~g.before & g.after).sum()),
        "preservation_rate": (g.before & g.after).sum() / g.before.sum() if g.before.sum() else float("nan"),
    }), include_groups=False).reset_index()


def smells(all_tasks_ids):
    path = ANALYSIS_DIR / "sonar" / "issues.csv"
    if not path.exists() or path.stat().st_size < 5:
        return pd.DataFrame()
    issues = pd.read_csv(path)
    if all_tasks_ids is not None:
        issues = issues[issues.task_id.isin(all_tasks_ids)]
    counts = issues.groupby(["stage", "prompt", "model", "rule", "rule_name"]).size().rename("count").reset_index()
    counts["share"] = counts["count"] / counts.groupby(["stage", "prompt", "model"])["count"].transform("sum")
    return counts.sort_values(["stage", "prompt", "model", "count"], ascending=[True, True, True, False])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--all-tasks", action="store_true", help="keep tasks whose reference solution fails")
    args = parser.parse_args()

    metrics = load(args.all_tasks)
    TABLES_DIR.mkdir(parents=True, exist_ok=True)
    tables = {
        "correctness": correctness(metrics),
        "rq1_generated_vs_human": compare(metrics, ("generated", "simple"), ("reference", "none", "human"), "generated vs human"),
        "rq2_code_smells": smells(None if args.all_tasks else metrics.task_id.unique()),
        "rq3_refactored_vs_generated": compare(metrics, ("refactored", "simple"), ("generated", "simple", None), "refactored vs generated"),
        "rq3_behaviour_preservation": behaviour_preservation(metrics),
        "rq4_quality_vs_simple_prompt": compare(metrics, ("generated", "quality"), ("generated", "simple", None), "quality vs simple prompt"),
    }
    tables["models_kruskal"], tables["models_dunn"] = between_models(metrics)
    for name, table in tables.items():
        table.to_csv(TABLES_DIR / f"{name}.csv", index=False)
        print(f"\n== {name} ==\n{table.head(30).to_string() if not table.empty else '(no data)'}")
