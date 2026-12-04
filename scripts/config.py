import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")

DATA_DIR = ROOT / "data" / "classeval"
DATASET_FILE = DATA_DIR / "ClassEval_data.json"
PROMPTS_DIR = ROOT / "prompts"
OUTPUTS_DIR = ROOT / "outputs"
REFERENCE_DIR = OUTPUTS_DIR / "reference"
GENERATED_DIR = OUTPUTS_DIR / "generated"
REFACTORED_DIR = OUTPUTS_DIR / "refactored"
ANALYSIS_DIR = ROOT / "analysis"
RESULTS_DIR = ROOT / "results"

TEMPERATURE = float(os.getenv("TEMPERATURE", "0"))
RUNS = int(os.getenv("RUNS", "1"))

MODELS = {
    "gpt": {
        "model": os.getenv("OPENAI_MODEL", "nvidia/nemotron-3-ultra-550b-a55b"),
        "base_url": os.getenv("OPENAI_BASE_URL") or None,
        "api_key": os.getenv("OPENAI_API_KEY"),
    },
    "gemini": {
        "model": os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite"),
        "base_url": "https://generativelanguage.googleapis.com/v1beta/openai/",
        "api_key": os.getenv("GEMINI_API_KEY"),
    },
    "open": {
        "model": os.getenv("OPEN_MODEL", "gemma-4-31b-it"),
        "base_url": os.getenv("OPEN_MODEL_BASE_URL", "https://generativelanguage.googleapis.com/v1beta/openai/"),
        "api_key": os.getenv("OPEN_MODEL_API_KEY"),
    },
}

PROMPT_VARIANTS = ("simple", "quality")
