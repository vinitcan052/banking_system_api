from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
import bcrypt
import secrets
from database import get_db
from models import User
from schemas import (
    UserResponse, UserCreate, Sign_in, 
    ForgotPasswordRequest, ResetPasswordRequest
)

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/sign_up", response_model=UserResponse, status_code=201)
def sign_up(user: UserCreate, db: Session = Depends(get_db)):
    if db.query(User).filter(User.email == user.email).first():
        raise HTTPException(status_code=400, detail="Email already exists")
    
    hashed_password = bcrypt.hashpw(user.password.encode("utf-8"), bcrypt.gensalt())
    new_user = User(
        name=user.name,
        email=user.email.strip(),
        phone=user.phone,
        password=hashed_password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.post("/sign_in")
def sign_in(login: Sign_in, db: Session = Depends(get_db)):
    # Use .strip() to ensure no accidental whitespace causes login failure
    user = db.query(User).filter(User.email == login.email.strip()).first()
    
    if not user or not bcrypt.checkpw(login.password.encode("utf-8"), user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    return {"user": {"email": user.email, "id": user.user_id}}

@router.post("/forgot-password")
def forgot_password(req: ForgotPasswordRequest, db: Session = Depends(get_db)):
    # Stripping email to ensure vinitcan@gmail.com is found even if extra space exists
    user = db.query(User).filter(User.email == req.email.strip()).first()
    
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    token = secrets.token_urlsafe(32)
    # Portfolio simulation returns token directly
    return {"message": "Reset link generated", "token": token}

@router.post("/reset-password")
def reset_password(req: ResetPasswordRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == req.email.strip()).first()
    
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Security check: prevent using the same password
    if bcrypt.checkpw(req.new_password.encode('utf-8'), user.password):
        raise HTTPException(status_code=400, detail="New password cannot be the same as the old one")

    # Hash and commit new password
    user.password = bcrypt.hashpw(req.new_password.encode('utf-8'), bcrypt.gensalt())
    db.commit()
    return {"status": "success", "message": "Password updated successfully"}
