from datetime import date
from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.config import settings
from app.database import get_db
from app.dependencies import get_current_user
from app.Models.models import User, DailyUsage, Subscription

router = APIRouter(prefix="/api/users", tags=["Users"])

def premium_active(db: Session, user_id: int) -> bool:
    sub = db.scalar(select(Subscription).where(
        Subscription.user_id == user_id,
        Subscription.status == "active",
        (Subscription.ends_at.is_(None)) | (Subscription.ends_at >= __import__("datetime").datetime.now())
    ).order_by(Subscription.id.desc()))
    return sub is not None

@router.get("/profile")
def profile(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    premium = premium_active(db, user.id)
    return {"id": user.id, "name": user.full_name, "email": user.email, "premium": premium}

@router.get("/usage")
def usage(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    row = db.scalar(select(DailyUsage).where(DailyUsage.user_id == user.id, DailyUsage.usage_date == date.today()))
    used = row.successful_conversions if row else 0
    premium = premium_active(db, user.id)
    return {"used": used, "daily_limit": None if premium else settings.free_daily_limit, "premium": premium}
