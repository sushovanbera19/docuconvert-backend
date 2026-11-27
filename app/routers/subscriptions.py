from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database import get_db
from app.dependencies import get_current_user
from app.Models.models import User, Subscription
from app.routers.users import premium_active

router = APIRouter(prefix="/api/subscriptions", tags=["Subscriptions"])

@router.get("")
def subscription_status(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    rows = db.scalars(select(Subscription).where(Subscription.user_id == user.id).order_by(Subscription.id.desc())).all()
    active = premium_active(db, user.id)
    return {
        "premium": active,
        "subscriptions": [
            {"id":s.id,"plan":s.plan_code,"status":s.status,"starts_at":s.starts_at,"ends_at":s.ends_at}
            for s in rows
        ],
        "message": "Purchases are not enabled yet. A verified payment provider must activate a subscription."
    }
