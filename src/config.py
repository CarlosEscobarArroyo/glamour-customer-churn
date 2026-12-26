import json
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
CONFIG_DIR = ROOT_DIR / "config"


def load_config(stage: str) -> dict:
    path = CONFIG_DIR / f"config_{stage}.json"
    return json.loads(path.read_text(encoding="utf-8"))