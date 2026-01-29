from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app.core import database, security
from app.models import user as user_model

router = APIRouter(tags=["Authentication"])

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(database.get_db)):
    # 1. Find user
    user = db.query(user_model.User).filter(user_model.User.email == form_data.username).first()
    
    # 2. Check password
    if not user or not security.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # 3. Create Token
    access_token = security.create_access_token(data={"sub": user.email})
    
    # 4. Return Token AND User Details (Role, Name, etc.)
    return {
        "access_token": access_token, 
        "token_type": "bearer",
        "role": user.role,       # <--- NEW
        "user_id": user.id,      # <--- NEW
        "email": user.email      # <--- NEW
    }