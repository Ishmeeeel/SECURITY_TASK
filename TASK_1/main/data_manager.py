# data_manager.py

import json
from typing import Dict, Any

# Filename for data storage
STUDENTS_FILE = "students.json"

def load_data() -> Dict[str, Any]:
    """Loads student data from the JSON file."""
    try:
        with open(STUDENTS_FILE, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {} # Return empty dictionary if file does not exist or is empty

def save_data(data: Dict[str, Any]):
    """Saves student data to the JSON file."""
    with open(STUDENTS_FILE, "w") as f:
        json.dump(data, f, indent=4)