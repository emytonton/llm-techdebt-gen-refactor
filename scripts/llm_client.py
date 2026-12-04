import re
import time

from openai import OpenAI

from config import MODELS, TEMPERATURE

CODE_BLOCK = re.compile(r"```(?:python|py)?\s*\n(.*?)(?:```|\Z)", re.DOTALL)
THOUGHT = re.compile(r"<(think|thought)>.*?</\1>", re.DOTALL)

_clients = {}


def client_for(model_key):
    if model_key not in _clients:
        spec = MODELS[model_key]
        _clients[model_key] = OpenAI(api_key=spec["api_key"], base_url=spec["base_url"], timeout=240)
    return _clients[model_key]


def complete(model_key, prompt, retries=6):
    spec = MODELS[model_key]
    for attempt in range(retries):
        try:
            response = client_for(model_key).chat.completions.create(
                model=spec["model"],
                temperature=TEMPERATURE,
                messages=[{"role": "user", "content": prompt}],
            )
            return response.choices[0].message.content or ""
        except Exception as error:
            if attempt == retries - 1:
                raise
            wait = 2 ** attempt * 5
            print(f"[{model_key}] {type(error).__name__}, retrying in {wait}s")
            time.sleep(wait)


def extract_code(text):
    text = THOUGHT.sub("", text)
    blocks = CODE_BLOCK.findall(text)
    if not blocks:
        return text.strip() + "\n"
    return max(blocks, key=len).strip() + "\n"
