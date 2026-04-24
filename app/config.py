import os
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    BOT_TOKEN: str
    DB_NAME: str = "bot.db"

    model_config = SettingsConfigDict(
        env_file=os.path.join(BASE_DIR, ".env"),
        env_file_encoding="utf-8",
    )

    @property
    def get_db_url(self) -> str:
        return f"sqlite+aiosqlite:///{self.DB_NAME}"


settings = Settings()
