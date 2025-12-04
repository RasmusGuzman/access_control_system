from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Dict


class AccessRequest(BaseModel):
    request_id: int
    user_id: int
    group: str
    requested_rights: Dict[str, bool]


class ValidationResult(BaseModel):
    request_id: int
    group: str
    is_valid: bool
    reason: Optional[str] = None

class RequestStatus(BaseModel):
    request_id: int
    user_id: int
    group: str
    status: str
    validated: Optional[bool] = None
    created_at: datetime

class NotificationResponse(BaseModel):
    request_id: int
    status: str
    reason: Optional[str] = None
