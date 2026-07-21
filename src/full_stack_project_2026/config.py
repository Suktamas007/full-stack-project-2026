"""Configuration module using environment variables and Pydantic."""

from pathlib import Path
from dotenv import load_dotenv
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

# Load .env from project root
env_path = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(dotenv_path=env_path)


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    access_token: str = Field(alias="ACCESS_TOKEN")
    phone_number_id: str = Field(alias="PHONE_NUMBER_ID")
    my_personal_phone: str = Field(alias="MY_PERSONAL_PHONE")

    model_config = SettingsConfigDict(
        env_file=env_path,
        case_sensitive=True,
        populate_by_name=True,
    )


settings = Settings()