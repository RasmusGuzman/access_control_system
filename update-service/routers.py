from fastapi import APIRouter, Depends, HTTPException
from starlette.responses import Response
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession

from database.schemas import AccessRequest, ValidationResult, RequestStatus, NotificationResponse
from services import RequestService
from database.request_repo import RequestRepository
from database.postgresql_connector import db_connector

router = APIRouter()


async def get_db() -> AsyncSession:
    async with db_connector.get_session() as session:
        yield session


@router.post("/request-access/", status_code=202)
async def request_access(
        request: AccessRequest,
        db: AsyncSession = Depends(get_db)
):
    """
    Endpoint для отправки запроса на доступ.
    """
    repo = RequestRepository(db)
    service = RequestService(repo)

    try:
        await service.submit_request(request)
        return {
            "message": "Request submitted",
            "request_id": request.request_id
        }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to submit request: {str(e)}"
        )


@router.post("/validation-result/")
async def receive_validation_result(
        result: ValidationResult,
        db: AsyncSession = Depends(get_db)
):
    """
    Endpoint для приёма результата валидации запроса.
    Обновляет статус запроса и права пользователя при успехе.
    """
    repo = RequestRepository(db)
    service = RequestService(repo)

    try:
        updated_request = await service.process_validation_result(result)
        return  {
            "message": "Запрос отправлен на обработку",
            "request_id": updated_request.request_id
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to process validation result: {str(e)}"
        )


@router.get("/requests/{request_id}/", response_model=NotificationResponse)
async def get_request_by_id(
        request_id: int,
        db: AsyncSession = Depends(get_db)
):
    """
    Endpoint для получения всех запросов пользователя.
    Возвращает историю заявок с их статусами.
    """
    repo = RequestRepository(db)
    service = RequestService(repo)

    try:
        request_by_id = await service.get_request_by_id(request_id)
        return request_by_id
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to retrieve requests: {str(e)}"
        )
