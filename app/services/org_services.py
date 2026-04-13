from sqlalchemy.orm import Session
from app.models.organization import Organization


# 🔍 Get organization
def get_organization(db: Session, org_id: int):
    return db.query(Organization).filter(
        Organization.id == org_id
    ).first()


# ✏️ Update organization
def update_organization(db: Session, org, data):
    if data.name:
        org.name = data.name

    db.commit()
    db.refresh(org)
    return org


# 🗑️ Delete organization (hard delete)
def delete_organization(db: Session, org):
    db.delete(org)
    db.commit()