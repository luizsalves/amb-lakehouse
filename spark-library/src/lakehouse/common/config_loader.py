from pathlib import Path
import json

def load_json_config(file_path: str) -> dict:
    path = Path(file_path)
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)
