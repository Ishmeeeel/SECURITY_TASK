# main.py

import data_manager
import auth
from fastapi import FastAPI, HTTPException, Depends, status
from pydantic import BaseModel
from typing import List, Dict

# Initialize FastAPI app
app = FastAPI()

# Pydantic models for data validation
class Product(BaseModel):
    id: int
    name: str
    price: float

class CartItem(BaseModel):
    product_id: int
    quantity: int

# --- Endpoints ---

@app.post("/admin/add_product/", response_model=Product, status_code=status.HTTP_201_CREATED)
def add_product(product: Product, admin_user: dict = Depends(auth.get_current_admin)):
    """
    Adds a new product to the store.
    This endpoint is only accessible to users with the 'admin' role.
    """
    products_data = data_manager.load_products()
    if str(product.id) in products_data:
        raise HTTPException(status_code=400, detail="Product ID already exists.")
    products_data[str(product.id)] = product.dict()
    data_manager.save_products(products_data)
    return product

@app.get("/products/", response_model=List[Product])
def get_products():
    """
    Retrieves all available products. This endpoint is public.
    """
    products_data = data_manager.load_products()
    return list(products_data.values())

@app.post("/cart/add/", status_code=status.HTTP_201_CREATED)
def add_to_cart(item: CartItem, current_user: dict = Depends(auth.get_current_user)):
    """
    Adds a product to the user's cart.
    Requires authentication, but any user can access it.
    """
    products_data = data_manager.load_products()
    
    if str(item.product_id) not in products_data:
        raise HTTPException(status_code=404, detail="Product not found.")
    
    # Use the username to uniquely identify the user's cart
    username = current_user["username"]
    cart_data = data_manager.load_cart()
    user_cart = cart_data.get(username, [])
    
    # Check if the product is already in the cart and update quantity
    found_item = next((i for i in user_cart if i["product_id"] == item.product_id), None)
    if found_item:
        found_item["quantity"] += item.quantity
    else:
        user_cart.append(item.dict())
    
    cart_data[username] = user_cart
    data_manager.save_cart(cart_data)
    
    return {"message": "Product added to cart successfully."}