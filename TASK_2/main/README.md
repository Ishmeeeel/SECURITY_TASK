# Task 2: Secure Shopping Cart API with Admin Access

This project demonstrates a role-based access control system in FastAPI. It has public, authenticated, and admin-only endpoints.

## Features

- **Role-based Access**: Users are assigned roles ('admin' or 'customer').
- **Admin-only endpoint**: Only admins can add new products to the catalog.
- **Public endpoint**: The product list is visible to everyone.
- **Authenticated endpoint**: Adding to the cart requires a user to be logged in.

## How to Run

1.  **Install dependencies**: `pip install fastapi uvicorn`
2.  **Run the application**: `uvicorn main:app --reload`
3.  **Use the API**:
    -   `GET /products/`: Public access.
    -   `POST /admin/add_product/`: Requires HTTP Basic Auth with `adminuser:adminpassword`.
    -   `POST /cart/add/`: Requires HTTP Basic Auth with any user (`customer1:customerpassword`).