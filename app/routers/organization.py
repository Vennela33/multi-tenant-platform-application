from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.organization_schema import OrgUpdate
from app.services.org_services import (
    get_organization,
    update_organization,
    delete_organization
)
from app.utils.dependencies import verify_token

router = APIRouter(prefix="/organizations", tags=["Organizations"])

@router.get("/me")
def get_my_org(
    db: Session = Depends(get_db),
    user=Depends(verify_token)
):
    org = get_organization(db, user.organization_id)

    if not org:
        raise HTTPException(404, "Organization not found")

    return org

@router.put("/me")
def update_my_org(
    data: OrgUpdate,
    db: Session = Depends(get_db),
    user=Depends(verify_token)
):
    if user.role != "admin":
        raise HTTPException(403, "Only admin")

    org = get_organization(db, user.organization_id)

    if not org:
        raise HTTPException(404, "Organization not found")

    return update_organization(db, org, data)

@router.delete("/me")
def delete_my_org(
    db: Session = Depends(get_db),
    user=Depends(verify_token)
):
    if user.role != "admin":
        raise HTTPException(403, "Only admin")

    org = get_organization(db, user.organization_id)

    if not org:
        raise HTTPException(404, "Organization not found")

    delete_organization(db, org)

    return {"msg": "Organization deleted"}