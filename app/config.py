import pathlib
from pydantic_settings import BaseSettings, SettingsConfigDict

# Define the path to the project's root directory
# This creates a reliable, absolute path to your main project folder
BASE_DIR = pathlib.Path(__file__).parent.parent

class Settings(BaseSettings):
    # Database stuff
    database_url: str

    # JWT authentication stuff
    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    model_config = SettingsConfigDict(env_file=f"{BASE_DIR}/.env")

settings = Settings()