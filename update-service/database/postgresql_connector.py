import asyncio
from typing import AsyncGenerator

from sqlalchemy.orm import sessionmaker
from contextlib import asynccontextmanager
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession

from .models import Base
from logger.get_logger import logger
from .db_config import DBConfig

DB_URL = DBConfig().full_url

class PostgresConnector():
    def __init__(self, db_url: str, pool_size: int = 20, max_overflow: int = 10):
        self.engine = create_async_engine(
            db_url,
            pool_size=pool_size,
            max_overflow=max_overflow,
            pool_pre_ping=True,
            pool_recycle=3600
        )
        self.AsyncSessionLocal = sessionmaker(
            bind=self.engine,
            class_=AsyncSession,
            expire_on_commit=False
        )

    @asynccontextmanager
    async def get_session(self) -> AsyncGenerator[AsyncSession, None]:
        session = self.AsyncSessionLocal()
        yield session
        await session.commit()
        await session.close()

    async def init_db(self) -> None:
        try:
            async with self.engine.begin() as conn:
                await conn.run_sync(Base.metadata.create_all)
            logger.info("База данных инициализирована")
        except asyncio.TimeoutError:
            logger.error("Timeout при инициализации БД")
            raise

    async def check_db_connection(self) -> bool:
        async with self.engine.connect():
            logger.info("Подключение к БД успешно")
            return True
db_connector = PostgresConnector(DB_URL)