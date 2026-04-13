from fastapi import APIRouter, Depends, HTTPException,Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.customer_schema import CustomerCreate, CustomerUpdate
from app.services.customer_service import (
    create_customer,
    get_customers,
    assign_customer,
    update_customer,
    get_customer_by_id,
    get_assigned_customers,
    get_all_assigned_customers
)
from app.utils.dependencies import verify_token
from app.models.customer import Customer

router = APIRouter(prefix="/customers", tags=["Customers"])


@router.post("/")
def create(data: CustomerCreate, db: Session = Depends(get_db), user=Depends(verify_token)):

    if user.role != "admin":
        raise HTTPException(403, "Only admin")

    return create_customer(db, data, user.organization_id)


@router.get("/allcustomers")
def list_customers(
    skip: int = 0,
    limit: int = 10,
    search: str = Query(None),
    db: Session = Depends(get_db),
    user=Depends(verify_token)
):
    return get_customers(db, user, skip, limit, search)

@router.get("/{customer_id}")
def get_customer(customer_id: int, db: Session = Depends(get_db), user=Depends(verify_token)):

    customer = get_customer_by_id(db, customer_id, user)

    if not customer:
        raise HTTPException(404, "Customer not found")

    return customer

@router.put("/{customer_id}")
def update(customer_id: int, data: CustomerUpdate, db: Session = Depends(get_db), user=Depends(verify_token)):

    customer = db.query(Customer).filter(
        Customer.id == customer_id,
        Customer.organization_id == user.organization_id
    ).first()

    if not customer:
        raise HTTPException(404, "Not found")

    # 🔥 IMPORTANT RULE
    if user.role == "member" and customer.assigned_to != user.id:
        raise HTTPException(403, "Not allowed")

    return update_customer(db, customer, data)


@router.delete("/{customer_id}")
def delete_customer(customer_id: int, db: Session = Depends(get_db), user=Depends(verify_token)):

    if user.role != "admin":
        raise HTTPException(403, "Only admin")

    customer = db.query(Customer).filter(
        Customer.id == customer_id,
        Customer.organization_id == user.organization_id
    ).first()

    if not customer:
        raise HTTPException(404, "Not found")

    customer.is_deleted = True
    db.commit()

    return {"msg": "Customer deleted"}


@router.put("/{customer_id}/restore")
def restore_customer(
    customer_id: int,
    db: Session = Depends(get_db),
    user=Depends(verify_token)
):
    if user.role != "admin":
        raise HTTPException(403, "Only admin")

    customer = db.query(Customer).filter(
        Customer.id == customer_id,
        Customer.organization_id == user.organization_id,
        Customer.is_deleted == True
    ).first()

    if not customer:
        raise HTTPException(404, "Deleted customer not found")

    customer.is_deleted = False
    db.commit()

    return {"msg": "Customer restored"}

@router.put("/{customer_id}/assign/{user_id}")
def assign(customer_id: int, user_id: int, db: Session = Depends(get_db), user=Depends(verify_token)):

    if user.role != "admin":
        raise HTTPException(403, "Only admin")

    customer = assign_customer(db, customer_id, user_id, user.organization_id)

    if not customer:
        raise HTTPException(404, "Customer not found")

    return {"assigned customer to members"}

from app.services.customer_service import get_all_assigned_customers

@router.get("/assigned")
def all_assigned(
    db: Session = Depends(get_db),
    current=Depends(verify_token)
):
    if current.role != "admin":
        raise HTTPException(403, "Only admin")

    return get_all_assigned_customers(db, current.organization_id)


@router.get("/assigned/me")
def my_customers(
    db: Session = Depends(get_db),
    current=Depends(verify_token)
):
    if current.role != "member":
        raise HTTPException(403, "Only members")

    return get_assigned_customers(db, current)




