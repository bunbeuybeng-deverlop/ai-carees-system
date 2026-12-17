from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from core.db import get_db
from core.depends import require_admin
from model.user import User
from model.companies import Company
from schemas.user import UserOut

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/", response_model=list[UserOut])
def get_users(
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin),
):
    users = db.query(User).all()

    company_ids = {u.company_id for u in users if u.company_id}
    companies = {}
    if company_ids:
        rows = db.query(Company).filter(Company.id.in_(company_ids)).all()
        companies = {c.id: c.name for c in rows}

    result = []
    for u in users:
        data = UserOut.model_validate(u).model_dump()
        data["company_name"] = companies.get(u.company_id)
        result.append(UserOut(**data))

    return result