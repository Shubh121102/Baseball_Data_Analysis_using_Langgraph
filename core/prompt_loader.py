import yaml
from pathlib import Path

_CONFIG_PATH = Path(__file__).resolve().parents[1] / "config" / "router_prompt.yaml"

def load_prompt(prompt_name: str) -> dict:
    with open(_CONFIG_PATH, "r", encoding="utf-8") as f:
        prompts = yaml.safe_load(f)

    if prompt_name not in prompts:
        raise KeyError(f"Prompt '{prompt_name}' not found in prompts.yaml")

    return prompts[prompt_name]