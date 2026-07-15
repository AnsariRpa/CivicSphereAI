from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    PROJECT_NAME: str = "CivicSphere AI"
    VERSION: str = "1.0.0"

    PROJECT_ID: str
    PROJECT_NUMBER: str

    LOCATION: str = "us-central1"

    VERTEX_MODEL: str = "gemini-2.5-pro"

    BIGQUERY_DATASET: str

    BUCKET_NAME: str

    GOOGLE_MAPS_API_KEY: str = ""

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


@lru_cache
def get_settings():
    return Settings()


settings = get_settings()