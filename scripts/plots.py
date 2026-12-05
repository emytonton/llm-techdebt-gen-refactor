import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

from config import RESULTS_DIR
from statistics_report import load

FIGURES_DIR = RESULTS_DIR / "figures"
COLORS = {"human": "#257de0", "gpt": "#f47230", "gemini": "#00b894", "open": "#f2a600"}
# Display names for the figures: the "gpt" slot runs Nemotron 3 Ultra, not a GPT model.
LABELS = {"human": "Humano", "gpt": "Nemotron 3\nUltra", "gemini": "Gemini 3.5\nFlash-Lite", "open": "Gemma 4\n31B"}
SHORT = {"human": "Humano", "gpt": "Nemotron", "gemini": "Gemini", "open": "Gemma"}
INK, MUTED, GRID = "#1f1f1f", "#6b6b6b", "#e6e6e6"

plt.rcParams.update({
    "font.size": 9, "axes.edgecolor": MUTED, "axes.labelcolor": INK, "xtick.color": MUTED,
    "ytick.color": MUTED, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "axes.grid.axis": "y", "grid.color": GRID, "grid.linewidth": 0.6,
    "axes.axisbelow": True, "figure.dpi": 150,
})


def per_task(metrics, stage, prompt, model, metric):
    subset = metrics[(metrics.stage == stage) & (metrics.prompt == prompt) & (metrics.model == model)]
    return subset.groupby("task_id")[metric].median().dropna()


def boxes(ax, series, labels, colors, hatches=None):
    parts = ax.boxplot(series, tick_labels=labels, patch_artist=True, widths=0.55,
                       medianprops={"color": INK, "linewidth": 1.2},
                       whiskerprops={"color": MUTED}, capprops={"color": MUTED},
                       flierprops={"marker": "o", "markersize": 3, "markerfacecolor": MUTED, "markeredgecolor": "none"})
    for index, patch in enumerate(parts["boxes"]):
        patch.set_facecolor(colors[index])
        patch.set_edgecolor("white")
        patch.set_alpha(0.85)
        if hatches and hatches[index]:
            patch.set_hatch(hatches[index])


def save(fig, name):
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    for extension in ("pdf", "png"):
        fig.savefig(FIGURES_DIR / f"{name}.{extension}", bbox_inches="tight")
    plt.close(fig)


def models_in(metrics):
    return [m for m in COLORS if m != "human" and m in set(metrics.model)]


def plot_rq1(metrics):
    models = models_in(metrics)
    series = [per_task(metrics, "reference", "none", "human", "td_density")]
    series += [per_task(metrics, "generated", "simple", m, "td_density") for m in models]
    fig, ax = plt.subplots(figsize=(3.4, 2.6))
    boxes(ax, series, [LABELS[m] for m in ["human"] + models], [COLORS[m] for m in ["human"] + models])
    ax.set_ylabel("Densidade de dívida (min/LOC)")
    save(fig, "rq1_td_density_generated_vs_human")


def plot_rq3(metrics):
    models = models_in(metrics)
    series, labels, colors, hatches = [], [], [], []
    for model in models:
        for stage, hatch in (("generated", None), ("refactored", "///")):
            series.append(per_task(metrics, stage, "simple", model, "td_density"))
            labels.append(f"{SHORT[model]}\n{'gerado' if stage == 'generated' else 'refat.'}")
            colors.append(COLORS[model])
            hatches.append(hatch)
    fig, ax = plt.subplots(figsize=(3.4, 2.6))
    boxes(ax, series, labels, colors, hatches)
    ax.set_ylabel("Densidade de dívida (min/LOC)")
    save(fig, "rq3_td_density_before_after_refactoring")


def plot_rq2(top=10):
    path = RESULTS_DIR / "tables" / "rq2_code_smells.csv"
    if not path.exists() or path.stat().st_size < 5:
        return
    smells = pd.read_csv(path)
    # Both prompts and all models, the same aggregation as the QP2 table in SUMMARY.md.
    generated = smells[smells.stage == "generated"]
    if generated.empty:
        return
    totals = generated.groupby(["rule", "rule_name"])["count"].sum().nlargest(top).iloc[::-1]
    labels = [f"{name} ({rule.split(':')[-1]})" if isinstance(name, str) and name else rule for rule, name in totals.index]
    fig, ax = plt.subplots(figsize=(6.8, 0.28 * len(totals) + 0.6))
    ax.barh(labels, totals.values, color=COLORS["human"], height=0.6)
    ax.grid(axis="x", color=GRID, linewidth=0.6)
    ax.grid(axis="y", visible=False)
    ax.set_xlabel("Ocorrências no código gerado (dois prompts, todos os modelos)")
    for y, value in enumerate(totals.values):
        ax.text(value, y, f" {value}", va="center", color=INK, fontsize=8)
    save(fig, "rq2_top_code_smells")


if __name__ == "__main__":
    metrics = load(all_tasks=False)
    if "td_density" in metrics:
        plot_rq1(metrics)
        plot_rq3(metrics)
    plot_rq2()
    print(f"saved {FIGURES_DIR}")
