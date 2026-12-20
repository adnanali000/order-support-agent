from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "order-support-agent"
    app_env: str = "local"
    log_level: str = "INFO"
    # Required. Set in .env — never hardcode credentials in source.
    database_url: str
    openai_api_key: str = ""
    openai_model: str = "gpt-4o-mini"
    openai_temperature: float = 0.2
    openai_max_tokens: int = 400


@lru_cache
def get_settings() -> Settings:
    return Settings()
