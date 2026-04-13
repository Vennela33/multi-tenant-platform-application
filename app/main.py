from fastapi import FastAPI
from app.database import Base, engine

# Import all models (VERY IMPORTANT for migrations & table creation)
from app.models import users, organization, customer
from app.routers import organization

from app.routers import auth, users, customers

app = FastAPI(
    title="Multi-Tenant CRM API",
    description="Backend system with organization-based data isolation",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)




app.include_router(auth.router)
app.include_router(organization.router)
app.include_router(users.router)
app.include_router(customers.router)