from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "Prompt Studio API"
    database_url: str = "sqlite:///./prompt_studio.db"
    ai_base_url: str | None = None
    ai_api_key: str | None = None
    ai_model: str | None = None
    max_import_chars: int = 200_000
    cors_origins: str = "http://localhost:5173,http://localhost:8080"
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

settings = Settings()
