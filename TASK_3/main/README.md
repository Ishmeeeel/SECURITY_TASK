# Task 3: Job Application Tracker with Secure Access

This API demonstrates how to secure data on a per-user basis. Each user, after authenticating, can only manage their own job applications.

## Features

- **User-specific Data**: Job applications are stored and retrieved based on the authenticated user's identity.
- **Secure Endpoints**: Both adding and viewing applications require authentication.
- **Data Isolation**: A user cannot access another user's application data.

## How to Run

1.  **Install dependencies**: `pip install fastapi uvicorn "passlib[bcrypt]"`
2.  **Run the application**: `uvicorn main:app --reload`
3.  **Use the API**:
    -   `POST /applications/` requires HTTP Basic Auth with a user from the `USER_DB` (e.g., `user1:password123`).
    -   `GET /applications/` requires authentication and will return only the applications submitted by that user.