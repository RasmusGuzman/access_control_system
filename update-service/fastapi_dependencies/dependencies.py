from typing import Annotated
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from database.request_repo import RequestRepository
from database.postgresql_connector import db_connector

from services.repo_services import RequestService


async def get_db() -> AsyncSession:
    async with db_connector.get_session() as session:
        yield session


def get_repository(
    session: Annotated[AsyncSession, Depends(get_db)]
) -> RequestRepository:
    return RequestRepository(session)


def get_service(
    repo: Annotated[RequestRepository, Depends(get_repository)]
) -> RequestService:
    return RequestService(repo)