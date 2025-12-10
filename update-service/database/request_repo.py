from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from .models import UserRequest, UserPermission
from api_routers.schemas import AccessRequest, ValidationResult
from datetime import datetime

class RequestRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_request(self, request: AccessRequest) -> UserRequest:
        db_request = UserRequest(
            request_id=request.request_id,
            user_id=request.user_id,
            group=request.group,
            status="pending",
            validated=None,
            requested_rights=request.requested_rights,
            created_at=datetime.utcnow()
        )
        self.session.add(db_request)
        await self.session.flush()
        return db_request

    async def get_request(self, request_id: int) -> UserRequest | None:
        return await self.session.get(UserRequest, request_id)

    async def update_validation_result(
        self,
        result: ValidationResult
    ) -> UserRequest:
        request = await self.get_request(result.request_id)
        if not request:
            raise ValueError("Request not found")

        request.validated = result.is_valid
        request.status = "approved" if result.is_valid else "rejected"
        request.updated_at = datetime.utcnow()

        if not result.is_valid:
            return request
        permission = await self.session.execute(
            select(UserPermission)
            .where(UserPermission.group == request.group)
             .where(UserPermission.user_id == request.user_id)
        )
        permission = permission.scalars().first()

        if permission:
            permission.rights = request.requested_rights
        else:
            permission = UserPermission(
                group=request.group,
                user_id=request.user_id,
                rights=request.requested_rights
            )
            self.session.add(permission)
        await self.session.flush()
        return request

