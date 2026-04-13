from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.users import User
from app.models.organization import Organization
from app.utils.auth import hash_password, verify_password, create_access_token


def register_user(db: Session, email: str, password: str, org_name: str):
    
    existing = db.query(User).filter(User.email == email).first()
    if existing:
        raise HTTPException(400, "Email already exists")

    # create organization
    org = Organization(name=org_name)
    db.add(org)
    db.commit()
    db.refresh(org)

    # create admin user
    user = User(
        email=email,
        hashed_password=hash_password(password),
        role="admin",
        organization_id=org.id
    )

    db.add(user)
    db.commit()

    return {"msg": "Organization + Admin created"}


def login_user(db, email, password):
    user = db.query(User).filter(User.email == email).first()

    if not user or not verify_password(password, user.hashed_password):
        return None

    token = create_access_token({
        "user_id": user.id,
        "role": user.role,
        "organization_id": user.organization_id
    })

    return {
        "access_token": token,
        "role": user.role
    }