# Multi-Tenant CRM System

##  Features
- Multi-tenant architecture
- JWT Authentication
- Role-based access (Admin / Member)
- Customer assignment system
- Pagination & Search
- Soft delete

---

##  Architecture
Router → Service → Model

---

##  Multi-Tenant Approach
All queries are scoped using:

organization_id

Ensures strict data isolation between tenants.

---

##  Setup

```bash
git clone repo
cd project
pip install -r requirements.txt