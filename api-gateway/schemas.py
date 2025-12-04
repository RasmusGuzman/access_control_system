from pydantic import BaseModel
from typing import Dict, Optional

class AccessRequestSchema(BaseModel):
    request_id: int
    group: str
    user_id: int
    requested_rights: Dict[str, bool]

class NotificationResponse(BaseModel):
    request_id: int
    status: str  # "pending", "completed", "rejected"
    reason: Optional[str] = None
