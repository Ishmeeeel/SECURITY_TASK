# Task 1: Secure Student Portal API

This is a FastAPI-based API for a secure student portal. It demonstrates user registration, login, and protected endpoints using HTTP Basic Authentication.

## Features

- **User Registration**: Students can sign up with a username and password. The password is securely hashed.
- **User Login**: Users can log in to verify their credentials.
- **Grades Retrieval**: A protected endpoint that requires authentication to view a student's grades.

## How to Run

1.  **Install dependencies**: `pip install fastapi uvicorn "passlib[bcrypt]"`
2.  **Run the application**: `uvicorn main:app --reload`
3.  **Use the API**:
    -   `POST /register/` with `{"username": "student1", "password": "password123"}`
    -   `POST /login/` with the same credentials.
    -   `GET /grades/` using HTTP Basic Authentication with `username:password`.