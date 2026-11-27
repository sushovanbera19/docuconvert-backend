from sqlalchemy import BigInteger, Boolean, Date, DateTime, Enum, ForeignKey, Integer, String, Text, TIMESTAMP, func
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base

class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    full_name: Mapped[str] = mapped_column(String(120))
    email: Mapped[str] = mapped_column(String(254), unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at = mapped_column(TIMESTAMP, server_default=func.current_timestamp())
    updated_at = mapped_column(TIMESTAMP, server_default=func.current_timestamp(), onupdate=func.current_timestamp())

class Subscription(Base):
    __tablename__ = "subscriptions"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("users.id", ondelete="CASCADE"))
    plan_code: Mapped[str] = mapped_column(Enum("monthly", "yearly"))
    status: Mapped[str] = mapped_column(Enum("pending", "active", "cancelled", "expired", "failed"), default="pending")
    provider: Mapped[str | None] = mapped_column(String(40), nullable=True)
    provider_subscription_id: Mapped[str | None] = mapped_column(String(191), nullable=True)
    starts_at = mapped_column(DateTime, nullable=True)
    ends_at = mapped_column(DateTime, nullable=True)
    created_at = mapped_column(TIMESTAMP, server_default=func.current_timestamp())
    updated_at = mapped_column(TIMESTAMP, server_default=func.current_timestamp(), onupdate=func.current_timestamp())

class DailyUsage(Base):
    __tablename__ = "daily_usage"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("users.id", ondelete="CASCADE"))
    usage_date: Mapped[object] = mapped_column(Date, nullable=False)
    successful_conversions: Mapped[int] = mapped_column(Integer, default=0)
    created_at = mapped_column(TIMESTAMP, server_default=func.current_timestamp())
    updated_at = mapped_column(TIMESTAMP, server_default=func.current_timestamp(), onupdate=func.current_timestamp())

class ConversionJob(Base):
    __tablename__ = "conversion_jobs"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("users.id", ondelete="CASCADE"))
    tool_code: Mapped[str] = mapped_column(Enum("doc2pdf", "pdf2doc", "xls2pdf", "ppt2pdf", "img2pdf", "txt2pdf", "pdf2txt", "pdf2xls"))
    original_filename: Mapped[str] = mapped_column(String(255))
    input_extension: Mapped[str] = mapped_column(String(12))
    output_extension: Mapped[str] = mapped_column(String(12))
    input_size_bytes: Mapped[int] = mapped_column(BigInteger)
    output_size_bytes: Mapped[int | None] = mapped_column(BigInteger, nullable=True)
    status: Mapped[str] = mapped_column(Enum("queued", "processing", "completed", "failed", "expired"), default="queued")
    input_storage_key: Mapped[str | None] = mapped_column(String(512), nullable=True)
    output_storage_key: Mapped[str | None] = mapped_column(String(512), nullable=True)
    error_message: Mapped[str | None] = mapped_column(String(500), nullable=True)
    created_at = mapped_column(TIMESTAMP, server_default=func.current_timestamp())
    completed_at = mapped_column(DateTime, nullable=True)
    expires_at = mapped_column(DateTime, nullable=True)
