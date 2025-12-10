from dataclasses import dataclass
from decouple import config


@dataclass(frozen=True)
class DBConfig:
    host: str = config("POSTGRES_DEFAULT_HOST")
    port: int = config("POSTGRES_DEFAULT_PORT")
    database: str = config("POSTGRES_DEFAULT_DB")
    user: str = config("POSTGRES_DEFAULT_USER")
    password: str = config("POSTGRES_DEFAULT_PASSWORD")
    echo: bool = True

    @property
    def full_url(self) -> str:
        return f"postgresql+asyncpg://{self.user}:{self.password}@{self.host}:{self.port}/{self.database}"

