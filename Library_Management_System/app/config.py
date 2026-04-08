from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    POSTGRES_DB_URL: str

    MONGO_DB_URL: str
    MONGO_DB_NAME: str

    APP_TITLE: str
    APP_DESCRIPTION: str

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        extra = "ignore"


# Instantiate settings
settings = Settings()
