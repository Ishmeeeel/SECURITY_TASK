# main.py

import data_manager
from typing import List, Dict
from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from pydantic import BaseModel, Field
from passlib.context import CryptContext

# Initialize FastAPI app
app = FastAPI()

# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
security = HTTPBasic()

# In-memory user database for this task
# In a real app, this would be in a DB
USER_DB = {
    "user1": {"username": "user1", "password_hash": pwd_context.hash("password123")},
    "user2": {"username": "user2", "password_hash": pwd_context.hash("password456")},
}

# Dependency to get current user based on authentication
def get_current_user(credentials: HTTPBasicCredentials = Depends(security)):
    user = USER_DB.get(credentials.username)
    if not user or not pwd_context.verify(credentials.password, user["password_hash"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Basic"},
        )
    return user

class JobApplication(BaseModel):
    job_title: str
    company: str
    date_applied: str
    status: str = "Applied" # Default value

# --- Endpoints ---

@app.post("/applications/", response_model=JobApplication, status_code=status.HTTP_201_CREATED)
def create_application(
    application: JobApplication, 
    current_user: dict = Depends(get_current_user)
):
    """
    Allows an authenticated user to create a new job application.
    The application is automatically linked to the user.
    """
    username = current_user["username"]
    all_applications = data_manager.load_data()
    
    # Store applications in a nested dictionary with the username as a key
    if username not in all_applications:
        all_applications[username] = []
    
    all_applications[username].append(application.dict())
    data_manager.save_data(all_applications)
    
    return application

@app.get("/applications/", response_model=List[JobApplication])
def get_user_applications(current_user: dict = Depends(get_current_user)):
    """
    Retrieves all job applications for the authenticated user.
    A user can only see their own applications.
    """
    username = current_user["username"]
    all_applications = data_manager.load_data()
    
    # Return the applications linked to the current user's username
    return all_applications.get(username, [])