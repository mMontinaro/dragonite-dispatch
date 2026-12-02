from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        extra="ignore",
        case_sensitive=False,
    )

    app_name: str
    database_url: str

    default_llm_provider: str = "unconfigured"
    default_llm_model: str = ""
    default_embedding_provider: str = "unconfigured"
    default_embedding_model: str = ""


@lru_cache
def get_settings() -> Settings:
    return Settings()