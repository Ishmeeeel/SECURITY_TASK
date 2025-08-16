# Task 4: Notes API with Token Authentication

This API uses JWT (JSON Web Token) authentication to secure notes on a per-user basis.

## Features

- **Token-based Authentication**: A `POST /login/` endpoint returns a JWT token.
- **Secure Endpoints**: Other endpoints (`/notes/`) require this token in the `Authorization` header.
- **User-specific Data**: Each user can only access their own notes.

## How to Run

1.  **Install dependencies**: `pip install fastapi uvicorn "passlib[bcrypt]" PyJWT`
2.  **Run the application**: `uvicorn main:app --reload`
3.  **Use the API**:
    -   `POST /login/` with `{"username": "john.doe", "password": "password123"}`. Copy the `access_token` from the response.
    -   `POST /notes/` with `{"title": "My first note", "content": "Hello World"}`. In your request header, set `Authorization: Bearer <your-access-token>`.
    -   `GET /notes/` using the same `Authorization` header.