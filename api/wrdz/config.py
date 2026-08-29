import logging

from pathlib import Path

from pydantic import Field, HttpUrl
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        validate_default=True,
        env_file=".env",
        env_file_encoding="utf-8",
        env_prefix="WRDZ_",
        extra="forbid",
    )

    # uvicorn
    host: str = "0.0.0.0"
    port: int = 8000
    reload: bool = False
    workers: int = 1

    # data
    data_root: Path = Field(default=Path("data"))

    # source
    wordlist_url: HttpUrl = "https://raw.githubusercontent.com/OpenTaal/opentaal-wordlist/master/wordlist.txt"

    @property
    def db_path(self) -> Path:
        return self.data_root / "words.db"

    @property
    def download_path(self) -> Path:
        return self.data_root / "words.txt"


settings = Settings()

log = logging.getLogger(__name__)
log.info(settings)
