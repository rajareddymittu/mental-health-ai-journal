from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import re
import uuid
from ..db import get_db
from ..models import User
from ..schemas import UserCreate, UserOut

router = APIRouter(prefix="/users", tags=["users"])

def generate_user_id(email: str) -> str:
    """Generate user ID from email or create random one if user_id format is invalid"""
    # Extract name part from email and sanitize
    name_part = email.split('@')[0].lower()
    name_part = re.sub(r'[^a-z0-9]', '', name_part)
    if len(name_part) < 3:
        name_part = 'user'
    # Add random suffix to ensure uniqueness
    random_suffix = str(uuid.uuid4())[:6].upper()
    return f"USR-{name_part}{random_suffix}"

@router.post("/register", response_model=UserOut)
def register(user: UserCreate, db: Session = Depends(get_db)):
    # Check if email exists
    existing_email = db.query(User).filter(User.email == user.email).first()
    if existing_email:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Determine user_id
    if user.user_id:
        # Validate user_id format: must start with letters, contain only alphanumeric and hyphens
        if not re.match(r'^[A-Za-z][A-Za-z0-9-]*$', user.user_id):
            raise HTTPException(status_code=400, detail="User ID must start with a letter and contain only letters, numbers, and hyphens")
        # Check if user_id already exists
        existing_id = db.query(User).filter(User.user_id == user.user_id).first()
        if existing_id:
            raise HTTPException(status_code=400, detail="This user ID is already taken")
        assigned_user_id = user.user_id
    else:
        # Auto-generate user_id
        assigned_user_id = generate_user_id(user.email)
    
    new_user = User(email=user.email, user_id=assigned_user_id)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
