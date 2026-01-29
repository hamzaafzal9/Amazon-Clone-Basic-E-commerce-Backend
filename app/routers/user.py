from fastapi import APIRouter, Depends, HTTPException, status
from app.core import deps # <--- MAKE SURE THIS IMPORT IS AT THE TOP
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models import user as user_model
from app.schemas import user as user_schema
from app.core import security

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.post("/", response_model=user_schema.UserResponse)
def create_user(user: user_schema.UserCreate, db: Session = Depends(get_db)):
    # 1. Check if email already exists
    db_user = db.query(user_model.User).filter(user_model.User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    # 2. Hash the password
    hashed_password = security.get_password_hash(user.password)

    # 3. Create the database object
    new_user = user_model.User(
        email=user.email,
        hashed_password=hashed_password,
        role=user.role
    )

    # 4. Save to database
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

# ADD THIS NEW FUNCTION AT THE BOTTOM
@router.get("/me", response_model=user_schema.UserResponse)
def read_users_me(current_user: user_model.User = Depends(deps.get_current_user)):
    """Fetch the current logged-in user's details"""
    return current_user