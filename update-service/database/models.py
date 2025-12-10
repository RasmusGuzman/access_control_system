from datetime import datetime
from sqlalchemy import Boolean, Integer, String, DateTime
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, DeclarativeBase


class Base(DeclarativeBase):
    pass

class UserPermission(Base):
    __tablename__ = "user_permissions"

    group: Mapped[str] = mapped_column(
        String(50),
        primary_key=True
    )
    user_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )
    rights: Mapped[dict] = mapped_column(
        JSONB,
        nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    def __repr__(self) -> str:
        return f"<UserPermission(user_id={self.user_id}, rights={self.rights})>"

class UserRequest(Base):
    __tablename__ = "user_requests"

    request_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )
    user_id: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )
    group: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )
    status: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )
    requested_rights: Mapped[dict] = mapped_column(
        JSONB,
        nullable=False
    )
    validated: Mapped[bool | None] = mapped_column(
        Boolean,
        nullable=True
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=datetime.utcnow
    )

    def __repr__(self) -> str:
        return (f"<UserRequest(request_id={self.request_id}, "
                f"user_id={self.user_id}, group={self.group}, "
                f"status={self.status}, validated={self.validated})>")
