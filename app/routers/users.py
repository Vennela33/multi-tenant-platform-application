from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.user_schema import UserCreate
from app.services.user_service import create_user, get_users_by_org,get_user_by_id
from app.utils.dependencies import verify_token,admin_only
from app.schemas.user_schema import UserUpdate
from app.services.user_service import update_user,delete_user,restore_user
from app.models.users import User
from app.services.customer_service import get_all_assigned_customers


router = APIRouter(prefix="/users", tags=["Users"])


# ADMIN → create member
@router.post("/")
def create(data: UserCreate, db: Session = Depends(get_db), user=Depends(verify_token)):

    if user.role != "admin":
        raise HTTPException(403, "Only admin allowed")
    

    return create_user(db, data.email, data.password, user.organization_id)


# ADMIN → view org users
@router.get("/")
def list_users(db: Session = Depends(get_db), current=Depends(verify_token)):

    if current.role != "admin":
        raise HTTPException(403, "Only admin")

    return get_users_by_org(db, current.organization_id)

@router.get("/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db), current=Depends(verify_token)):

    if current.role != "admin":
        raise HTTPException(403, "Only admin")

    user = get_user_by_id(db, user_id, current.organization_id)

    if not user:
        raise HTTPException(404, "User not found")

    return user


@router.put("/{user_id}")
def update_user_api(user_id: int, data: UserUpdate, db: Session = Depends(get_db), current=Depends(verify_token)):

    if current.role != "admin":
        raise HTTPException(403, "Only admin")

    user = get_user_by_id(db, user_id, current.organization_id)

    if not user:
        raise HTTPException(404, "User not found")

    return update_user(db, user, data)

from app.services.user_service import delete_user

@router.delete("/{user_id}")
def delete_user_api(user_id: int, db: Session = Depends(get_db), current=Depends(verify_token)):

    if current.role != "admin":
        raise HTTPException(403, "Only admin")

    user = get_user_by_id(db, user_id, current.organization_id)

    if not user:
        raise HTTPException(404, "User not found")

    delete_user(db, user)

    return {"msg": "User soft deleted"}


@router.put("/{user_id}/restore")
def restore_user_api(user_id: int, db: Session = Depends(get_db), current=Depends(verify_token)):

    if current.role != "admin":
        raise HTTPException(403, "Only admin")

    user = db.query(User).filter(
        User.id == user_id,
        User.organization_id == current.organization_id,
        User.is_deleted == True
    ).first()

    if not user:
        raise HTTPException(404, "Deleted user not found")

    return restore_user(db, user)

from app.services.customer_service import get_assigned_customers

