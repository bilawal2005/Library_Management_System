"""Application configuration settings."""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str
    POSTGRES_HOST: str = "localhost"
    POSTGRES_PORT: int = 5432

    MONGO_HOST: str = "localhost"
    MONGO_PORT: int = 27017
    MONGO_DB_NAME: str = "library_db"

    APP_TITLE: str
    APP_DESCRIPTION: str

    @property
    def POSTGRES_DB_URL(self) -> str:
        """Construct PostgreSQL database URL."""
        return (
            f"postgresql+psycopg2://{self.POSTGRES_USER}:"
            f"{self.POSTGRES_PASSWORD}@{self.POSTGRES_HOST}:"
            f"{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
        )

    @property
    def MONGO_DB_URL(self) -> str:
        """Construct MongoDB database URL."""
        return f"mongodb://{self.MONGO_HOST}:{self.MONGO_PORT}"

    class Config:
        """Pydantic configuration for settings."""

        env_file = ".env"


settings = Settings()
