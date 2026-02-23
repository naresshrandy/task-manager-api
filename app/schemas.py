from pydantic import BaseModel, EmailStr
from typing import Optional

# ------------------------------------
# User schemas
# ------------------------------------
class UserCreate(BaseModel):
    email: str
    password: str

class UserResponse(BaseModel):
    id: int
    email: str

    class Config:
        from_attributes = True

# ------------------------------------
# Token schemas
# ------------------------------------
class Token(BaseModel):
    access_token: str
    token_type: str

# ------------------------------------
# Task schemas
# ------------------------------------
class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    completed: bool = False

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None

class TaskResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    completed: bool
    owner_id: int

    class Config:
        from_attributes = True