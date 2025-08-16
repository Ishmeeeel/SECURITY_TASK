# main.py

import data_manager
from typing import Dict, List, Optional
from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from pydantic import BaseModel
from passlib.context import CryptContext

# Initialize FastAPI app
app = FastAPI()

# Password hashing context using bcrypt
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Security scheme for HTTP Basic Authentication
security = HTTPBasic()

# Pydantic models for data validation
class UserIn(BaseModel):
    username: str
    password: str

class Student(UserIn):
    grades: List[Dict[str, float]]

# Helper function to hash a password
def get_password_hash(password):
    return pwd_context.hash(password)

# Helper function to verify a password
def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

# Dependency function to get the current authenticated user
def get_current_user(credentials: HTTPBasicCredentials = Depends(security)):
    students_data = data_manager.load_data()
    user_data = students_data.get(credentials.username)
    
    # Check if user exists and password is correct
    if not user_data or not verify_password(credentials.password, user_data["password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Basic"},
        )
    return user_data

# --- Endpoints ---

@app.post("/register/")
def register_student(user: UserIn):
    """
    Registers a new student by hashing their password and saving to a file.
    """
    students_data = data_manager.load_data()
    if user.username in students_data:
        raise HTTPException(status_code=400, detail="Username already registered")
    
    # Hash the password before saving it
    hashed_password = get_password_hash(user.password)
    students_data[user.username] = {
        "username": user.username,
        "password": hashed_password,
        "grades": [] # Initialize with an empty list of grades
    }
    data_manager.save_data(students_data)
    return {"message": "User registered successfully"}

@app.post("/login/")
def login(user: UserIn):
    """
    Authenticates a user and confirms successful login.
    """
    students_data = data_manager.load_data()
    user_data = students_data.get(user.username)
    
    if not user_data or not verify_password(user.password, user_data["password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password"
        )
    return {"message": "Login successful"}

@app.get("/grades/")
def get_grades(current_user: dict = Depends(get_current_user)):
    """
    Retrieves the grades for the authenticated student.
    Requires HTTP Basic Authentication.
    """
    # The current_user dependency handles authentication, so we can directly use its data
    return {"grades": current_user["grades"]}