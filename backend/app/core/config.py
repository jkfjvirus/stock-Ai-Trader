from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # App
    PROJECT_NAME: str = "Stock AI Trader API"
    API_V1_PREFIX: str = "/api/v1"
    ENVIRONMENT: str = "development"
    SECRET_KEY: str = "change-me-in-production"

    # Database & Redis
    DATABASE_URL: str = "postgresql+asyncpg://postgres:postgres@db:5432/stock_ai"
    REDIS_URL: str = "redis://redis:6379/0"

    # Korea Investment & Securities (KIS) OpenAPI
    KIS_IS_PAPER: bool = True
    KIS_APP_KEY: str = ""
    KIS_APP_SECRET: str = ""
    KIS_ACCOUNT_NO: str = ""

    # AI & Push Notification
    GEMINI_API_KEY: str = ""
    FIREBASE_CREDENTIALS_PATH: str = ""

    # Risk & Signal Policy
    DEFAULT_MAX_BUDGET_KRW: int = 1_000_000
    SIGNAL_TTL_SECONDS: int = 180
    MAX_SLIPPAGE_PCT: float = 3.0

    # Active Providers (추후 'kiwoom', 'openai' 등으로 확장)
    ACTIVE_BROKER: str = "kis"
    AI_PROVIDER: str = "gemini"

    # Korea Investment & Securities (KIS) OpenAPI
    KIS_IS_PAPER: bool = True
    KIS_APP_KEY: str = ""
    KIS_APP_SECRET: str = ""
    KIS_ACCOUNT_NO: str = ""

    # AI & Push Notification
    GEMINI_API_KEY: str = ""
    GEMINI_MODEL: str = "gemini-2.5-flash"
    FIREBASE_CREDENTIALS_PATH: str = ""

@lru_cache
def get_settings() -> Settings:
    return Settings()
