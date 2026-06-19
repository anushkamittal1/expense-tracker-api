from fastapi import Depends, HTTPException, status
from app.routes.oauth2 import get_current_user
from app.models import User
from sqlalchemy.orm import Session
from app.database import get_db

def require_role(required_role: str):
    def role_checker(user_email: str = Depends(get_current_user),
                     db: Session = Depends(get_db)):

        print("EMAIL:", user_email)

        user = db.query(User).filter(
            User.email == user_email
        ).first()

        print("USER:", user)
        print("ROLE:", user.role if user else None)
        print("REQUIRED:", required_role)

        if not user or user.role != required_role:
            raise HTTPException(
                status_code=403,
                detail="You don't have permission"
            )

        return user

    return role_checker