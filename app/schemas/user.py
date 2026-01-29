from pydantic import BaseModel, EmailStr
from typing import Optional

# 1. Base Schema (Shared properties)
class UserBase(BaseModel):
    email: EmailStr

# 2. Create Schema (What the user sends to register)
# We MUST have the password here
class UserCreate(UserBase):
    password: str
    role: str = "customer"  # Default to customer

# 3. Response Schema (What we send back to the user)
# We strictly exclude the password here for security
class UserResponse(UserBase):
    id: int
    is_active: bool
    role: str

    class Config:
        from_attributes = True  # Allows Pydantic to read data from SQLAlchemy models
    