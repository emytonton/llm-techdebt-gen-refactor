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
RUNS = int(os.getenv("RUNS", "3"))

MODELS = {
    "gpt": {
        "model": os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        "base_url": None,
        "api_key": os.getenv("OPENAI_API_KEY"),
    },
    "gemini": {
        "model": os.getenv("GEMINI_MODEL", "gemini-2.0-flash"),
        "base_url": "https://generativelanguage.googleapis.com/v1beta/openai/",
        "api_key": os.getenv("GEMINI_API_KEY"),
    },
    "open": {
        "model": os.getenv("OPEN_MODEL", "qwen2.5-coder:7b"),
        "base_url": os.getenv("OPEN_MODEL_BASE_URL", "http://localhost:11434/v1"),
        "api_key": os.getenv("OPEN_MODEL_API_KEY", "ollama"),
    },
}

PROMPT_VARIANTS = ("simple", "quality")
