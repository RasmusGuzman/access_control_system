from fastapi import APIRouter, Depends, HTTPException
from starlette.responses import Response
from fastapi.responses import JSONResponse

from .schemas import AccessRequest, ValidationResult, NotificationResponse
from fastapi_dependencies.dependencies import get_db, get_repository, get_service
from services.repo_services import RequestService
from database.request_repo import RequestRepository

router = APIRouter()


@router.post("/request-access/", status_code=202)
async def request_access(
        request: AccessRequest,
        service: RequestService = Depends(get_service)
):
    await service.submit_request(request)
    return {
        "message": "Request submitted",
        "request_id": request.request_id
    }


@router.post("/validation-result/")
async def receive_validation_result(
        result: ValidationResult,
        service: RequestService = Depends(get_service)
):
    updated_request = await service.process_validation_result(result)
    return  {
        "message": "Запрос отправлен на обработку",
        "request_id": updated_request.request_id
    }

@router.get("/requests/{request_id}/", response_model=NotificationResponse)
async def get_request_by_id(
        request_id: int,
        service: RequestService = Depends(get_service)
):

    request_by_id = await service.get_request_by_id(request_id)
    return request_by_id
