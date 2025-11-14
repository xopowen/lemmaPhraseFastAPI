from pathlib import Path

from dotenv import load_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict

# Корень проекта (где лежит .env)
BASE_DIR = Path(__file__).resolve().parent.parent.parent
ENV_FILE = BASE_DIR / ".env"

# Явно загружаем .env с приоритетом перед системными переменными
# encoding='utf-8-sig' автоматически удаляет BOM
load_dotenv(ENV_FILE, override=True, encoding='utf-8-sig')


class Settings(BaseSettings):
    # Общие настройки
    PROJECT_NAME: str
    API_V1_STR: str
    AUTH_KEY: str
    # Security
    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int
    MASK_LEN_LIST_PHRASE:int = 1000
    model_config = SettingsConfigDict(
        case_sensitive=False,
        extra="ignore"
    )


settings = Settings()
