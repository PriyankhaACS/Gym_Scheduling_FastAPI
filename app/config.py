from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
  #database stuff
  database_url: str

  #JWT authentication stuff ()I'll be adding these later
  secret_key: str
  algorithm: str= "HS256"
  access_token_expire_minutes: int=30

  model_config=SettingsConfigDict(env_file="../.env")

settings= Settings()