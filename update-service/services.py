from database.request_repo import RequestRepository
from database.schemas import AccessRequest, ValidationResult, RequestStatus, NotificationResponse
from fastapi import HTTPException

class RequestService:
    def __init__(self, repo: RequestRepository):
        self.repo = repo

    async def submit_request(self, request: AccessRequest):
        try:
            await self.repo.create_request(request)
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    async def process_validation_result(self, result: ValidationResult) -> RequestStatus:
        try:
            updated_request = await self.repo.update_validation_result(result)
            return RequestStatus(
                request_id=updated_request.request_id,
                user_id=updated_request.user_id,
                group=updated_request.group,
                status=updated_request.status,
                validated=updated_request.validated,
                created_at=updated_request.created_at
            )
        except ValueError:
            raise HTTPException(status_code=404, detail="Request not found")
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    async def get_request_by_id(self, request_id: int) -> NotificationResponse:
        try:
            request_found = await self.repo.get_request(request_id=request_id)

            if request_found.status == "pending":
                reason = "Didn't get a response from the validator"
            elif request_found.status == "approved":
                reason = "Request approved"
            else:
                reason = "Request rejected"

            return NotificationResponse(
                request_id=request_found.request_id,
                status=request_found.status,
                reason=reason
            )

        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
