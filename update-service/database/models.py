from sqlalchemy import Column, String, DateTime, Boolean, Integer
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()


class UserPermission(Base):
    __tablename__ = 'user_permissions'

    group = Column(String(50), primary_key=True)
    user_id = Column(Integer, primary_key=True)
    rights = Column(JSONB, nullable=False)
    updated_at = Column(
        DateTime(timezone=True),
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    def __repr__(self):
        return f"<UserPermission(user_id={self.user_id}, rights={self.rights})>"

class UserRequest(Base):
    __tablename__ = 'user_requests'

    request_id = Column(Integer, primary_key=True)
    user_id = Column(Integer, nullable=False)
    group = Column(String(50), nullable=False)
    status = Column(String(50), nullable=False)
    requested_rights = Column(JSONB, nullable=False)
    validated = Column(Boolean, nullable=True)
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)

    def __repr__(self):
        return f"<UserRequest(request_id={self.request_id}, user_id={self.user_id}, group={self.group}, status={self.status}, validated={self.validated})>"