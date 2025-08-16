# auth.py
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBasic, HTTPBasicCredentials

# In-memory "user" database for demonstration purposes
USERS_DB = {
    "adminuser": {"password": "adminpassword", "role": "admin"},
    "customer1": {"password": "customerpassword", "role": "customer"},
    "customer2": {"password": "customerpassword", "role": "customer"},
}

security = HTTPBasic()

def get_current_user(credentials: HTTPBasicCredentials = Depends(security)):
    """Authenticates the user and returns their data."""
    user = USERS_DB.get(credentials.username)
    if not user or user["password"] != credentials.password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Basic"},
        )
    return user

def get_current_admin(user: dict = Depends(get_current_user)):
    """
    Dependency to check if the authenticated user is an admin.
    This function acts as a role-based guard.
    """
    if user["role"] != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not have permission to access this resource."
        )
    return user