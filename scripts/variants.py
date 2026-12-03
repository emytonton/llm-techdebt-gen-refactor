from config import GENERATED_DIR, REFACTORED_DIR, REFERENCE_DIR


def all_variants():
    variants = [{"stage": "reference", "prompt": "none", "model": "human", "run": 0, "path": REFERENCE_DIR}]
    for stage, root in (("generated", GENERATED_DIR), ("refactored", REFACTORED_DIR)):
        for path in sorted(root.glob("*/*/run*")):
            if path.is_dir():
                prompt, model, run = path.relative_to(root).parts
                variants.append({
                    "stage": stage,
                    "prompt": prompt,
                    "model": model,
                    "run": int(run.removeprefix("run")),
                    "path": path,
                })
    return variants


def variant_key(variant):
    if variant["stage"] == "reference":
        return "reference"
    return f"{variant['stage']}-{variant['prompt']}-{variant['model']}-run{variant['run']}"
