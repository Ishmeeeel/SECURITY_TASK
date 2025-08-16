# data_manager.py
import json
from typing import Dict, Any

APPLICATIONS_FILE = "applications.json"

def load_data() -> Dict[str, Any]:
    """Loads all application data."""
    try:
        with open(APPLICATIONS_FILE, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_data(data: Dict[str, Any]):
    """Saves all application data."""
    with open(APPLICATIONS_FILE, "w") as f:
        json.dump(data, f, indent=4)