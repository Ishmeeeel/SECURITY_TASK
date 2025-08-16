# data_manager.py
import json
from typing import Dict, Any

NOTES_FILE = "notes.json"

def load_data() -> Dict[str, Any]:
    """Loads all notes data."""
    try:
        with open(NOTES_FILE, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_data(data: Dict[str, Any]):
    """Saves all notes data."""
    with open(NOTES_FILE, "w") as f:
        json.dump(data, f, indent=4)