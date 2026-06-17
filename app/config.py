"""Application configuration settings."""
import base64

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str
    POSTGRES_HOST: str = "localhost"
    POSTGRES_PORT: int = 5432

    MONGO_HOST: str = "localhost"
    MONGO_USERNAME: str = "mongoadmin"
    MONGO_PASSWORD: str = "123"
    MONGO_PORT: int = 27017
    MONGO_DB_NAME: str = "library_db"

    JAEGER_ENABLE_TRACING: bool = False                # Feature flag — keeps tracing OFF by default
    JAEGER_ENDPOINT: str = "http://localhost:4317"     # Jaeger Collector OTLP gRPC endpoint
    JAEGER_DEBUG_LOGS: bool = False                    # Emit a diagnostic span on startup

    # Service identity (appears in Jaeger UI)
    OTEL_SERVICE_NAME: str = "library-management-system"
    OTEL_DEPLOYMENT_ENVIRONMENT: str = "development"

    # Basic Auth (optional — only if your collector requires it)
    JAEGER_BASIC_AUTH_USERNAME: str | None = None
    JAEGER_BASIC_AUTH_PASSWORD: str | None = None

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
        return f"mongodb://{self.MONGO_USERNAME}:{self.MONGO_PASSWORD}@{self.MONGO_HOST}:{self.MONGO_PORT}/{self.MONGO_DB_NAME}?authSource=admin"

    def get_basic_auth_metadata(self) -> tuple[tuple[str, str], ...] | None:
        """Return gRPC metadata for Basic Auth, or None if not configured."""
        if not self.JAEGER_BASIC_AUTH_USERNAME or not self.JAEGER_BASIC_AUTH_PASSWORD:
            return None
        token = base64.b64encode(
            f"{self.JAEGER_BASIC_AUTH_USERNAME}:{self.JAEGER_BASIC_AUTH_PASSWORD}".encode()
        ).decode("utf-8")
        return (("authorization", f"Basic {token}"),)

    class Config:
        """Pydantic configuration for settings."""

        env_file = ".env"
        extra = "ignore"


settings = Settings()
