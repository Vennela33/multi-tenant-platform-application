from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.customer import Customer
from app.models.users import User
from sqlalchemy import or_


def create_customer(db: Session, data, org_id: int):
    customer = Customer(
        name=data.name,
        email=data.email,
        phone=data.phone,
        organization_id=org_id
    )
    db.add(customer)
    db.commit()
    db.refresh(customer)
    return customer




def get_customers(
    db: Session,
    user,
    skip: int = 0,
    limit: int = 10,
    search: str = None
):
    query = db.query(Customer).filter(
        Customer.organization_id == user.organization_id,
        Customer.is_deleted == False   # ✅ exclude deleted
    )

    # 🔐 MEMBER restriction
    if user.role == "member":
        query = query.filter(Customer.assigned_to == user.id)

    # 🔍 SEARCH (optional)
    if search:
        query = query.filter(
            or_(
                Customer.name.ilike(f"%{search}%"),
                Customer.email.ilike(f"%{search}%")
            )
        )

    # 📄 PAGINATION
    customers = query.offset(skip).limit(limit).all()

    return customers


def assign_customer(db: Session, customer_id: int, user_id: int, org_id: int):
    customer = db.query(Customer).filter(
        Customer.id == customer_id,
        Customer.organization_id == org_id,
        Customer.is_deleted==False
    ).first()

    if not customer:
        raise HTTPException(404,"Customer not found")
    member = db.query(User).filter(
        User.id == user_id,
        User.organization_id == org_id,
        User.is_deleted == False
    ).first()
    if not member:
        raise HTTPException(404, "User not found")

    if member.role != "member":
        raise HTTPException(400, "Can assign only to members")

    customer.assigned_to = member.id
    db.commit()
    db.refresh(customer)
    return customer

def get_assigned_customers(db: Session, user):

    return db.query(Customer).filter(
        Customer.organization_id == user.organization_id,
        Customer.assigned_to == user.id,
        Customer.is_deleted == False
    ).all()

def get_all_assigned_customers(db: Session, org_id: int):

    return db.query(Customer).filter(
        Customer.organization_id == org_id,
        Customer.assigned_to != None,
        Customer.is_deleted == False
    ).all()


def update_customer(db: Session, customer, data):
    if data.name:
        customer.name = data.name
    if data.email:
        customer.email = data.email
    if data.phone:
        customer.phone = data.phone

    db.commit()
    db.refresh(customer)
    return customer

def get_customer_by_id(db: Session, customer_id: int, user):
    query = db.query(Customer).filter(
        Customer.id == customer_id,
        Customer.organization_id == user.organization_id,
        Customer.is_deleted == False
    )

    if user.role == "member":
        query = query.filter(Customer.assigned_to == user.id)

    return query.first()