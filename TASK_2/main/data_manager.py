# data_manager.py
import json
from typing import Dict, Any

PRODUCTS_FILE = "products.json"
CART_FILE = "cart.json"

def load_products() -> Dict[str, Any]:
    """Loads product data."""
    try:
        with open(PRODUCTS_FILE, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_products(data: Dict[str, Any]):
    """Saves product data."""
    with open(PRODUCTS_FILE, "w") as f:
        json.dump(data, f, indent=4)

def load_cart() -> Dict[str, Any]:
    """Loads cart data."""
    try:
        with open(CART_FILE, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_cart(data: Dict[str, Any]):
    """Saves cart data."""
    with open(CART_FILE, "w") as f:
        json.dump(data, f, indent=4)