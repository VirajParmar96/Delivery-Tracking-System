from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache

class AppConfig(BaseSettings):
    # Map the env var name to your model field
    db_url: str = Field(validation_alias="SQLALCHEMY_DATABASE_URL")
    secret_key: str = Field(validation_alias="JWT_SECRET")
    algorithm: str = Field(validation_alias="ALGORITHM")
    access_expire_min: int = Field(validation_alias="ACCESS_TOKEN_EXPIRE_MINUTES")
    refresh_expire_days: int = Field(validation_alias="REFRESH_TOKEN_EXPIRE_DAYS")
    
    model_config = SettingsConfigDict(env_file=".env")
    
@lru_cache
def get_app_config() -> object:
    """Use to get the AppConfig values which contains environment variables

    Returns:
        object: contains environment variables
    """
    return AppConfig()
