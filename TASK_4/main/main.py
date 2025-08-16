# main.py

import data_manager
import jwt
import datetime
from typing import List, Optional
from fastapi import FastAPI, HTTPException, Depends, status, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from passlib.context import CryptContext

# Initialize FastAPI app
app = FastAPI()

# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# JWT secret key and algorithm
# In a production app, use an environment variable for the secret
SECRET_KEY = "your-secret-key"
ALGORITHM = "HS256"

# A security scheme for HTTP Bearer token
oauth2_scheme = HTTPBearer()

# In-memory user database
USER_DB = {
    "john.doe": {"username": "john.doe", "password_hash": pwd_context.hash("password123")},
    "jane.smith": {"username": "jane.smith", "password_hash": pwd_context.hash("password456")},
}

# Pydantic models
class UserLogin(BaseModel):
    username: str
    password: str

class Note(BaseModel):
    title: str
    content: str
    date: str = datetime.datetime.now().isoformat()

# Dependency to verify the JWT token
def get_current_user_from_token(token: HTTPAuthorizationCredentials = Depends(oauth2_scheme)):
    """
    Decodes and validates a JWT token from the Authorization header.
    """
    try:
        payload = jwt.decode(token.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise HTTPException(status_code=401, detail="Invalid token")
        return username
    except jwt.PyJWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

# --- Endpoints ---

@app.post("/login/")
def login(user: UserLogin):
    """
    Authenticates a user and returns a JWT token.
    """
    db_user = USER_DB.get(user.username)
    if not db_user or not pwd_context.verify(user.password, db_user["password_hash"]):
        raise HTTPException(status_code=401, detail="Incorrect username or password")
    
    # Create the JWT token
    to_encode = {"sub": user.username, "exp": datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=30)}
    token = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    
    return {"access_token": token, "token_type": "bearer"}

@app.post("/notes/", status_code=status.HTTP_201_CREATED)
def create_note(note: Note, username: str = Depends(get_current_user_from_token)):
    """
    Creates a new note for the authenticated user.
    Requires a valid JWT token in the Authorization header.
    """
    all_notes = data_manager.load_data()
    if username not in all_notes:
        all_notes[username] = []
    
    all_notes[username].append(note.dict())
    data_manager.save_data(all_notes)
    
    return {"message": "Note created successfully."}

@app.get("/notes/", response_model=List[Note])
def get_notes(username: str = Depends(get_current_user_from_token)):
    """
    Retrieves all notes for the authenticated user.
    Requires a valid JWT token.
    """
    all_notes = data_manager.load_data()
    return all_notes.get(username, [])