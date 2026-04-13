from sqlalchemy.orm import Session
from app.models.users import User
from app.utils.auth import hash_password


def create_user(db: Session, email: str, password: str, org_id: int):
    user = User(
        email=email,
        hashed_password=hash_password(password),
        role="member",
        organization_id=org_id
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def get_users_by_org(db: Session, org_id: int):
    return db.query(User).filter(User.organization_id == org_id).all()




# 🔍 Get single user (same org only)
def get_user_by_id(db: Session, user_id: int, org_id: int):
    return db.query(User).filter(
        User.id == user_id,
        User.organization_id == org_id
    ).first()


# ✏️ Update user
def update_user(db: Session, user, data):
    if data.email:
        user.email = data.email
    if data.password:
        user.hashed_password = hash_password(data.password)
    if data.role:
        user.role = data.role

    db.commit()
    db.refresh(user)
    return user


# 🗑️ Delete user (hard delete)
def delete_user(db: Session, user):
    user.is_deleted=True
    db.commit()


def restore_user(db: Session, user):
    user.is_deleted = False
    db.commit()
    db.refresh(user)
    return user

def get_deleted_users(db: Session, org_id: int):
    return db.query(User).filter(
        User.organization_id == org_id,
        User.is_deleted == True
    ).all()


def get_org_users(db: Session, org_id: int):
    return db.query(User).filter(
        User.organization_id == org_id,
        User.is_deleted == False
    ).all()