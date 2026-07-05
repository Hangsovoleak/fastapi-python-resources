from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path

BASE_URL = Path(__file__).resolve().parent.parent # adjust .parent count depending on the depth of your project structure
_base_config = SettingsConfigDict(
        env_file=BASE_URL / "./.env",
        env_ignore_empty=True,
        extra="ignore",
    )

class DatabaseSettings(BaseSettings):
    POSTGRES_SERVER: str
    POSTGRES_PORT: int
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str

    REDIS_HOST: str
    REDIS_PORT: str
    # point to the absolute path of the .env file
    model_config = _base_config

    @property
    def POSTGRES_URL(self):
        return f"postgresql+asyncpg://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_SERVER}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"

class SecuritySettings(BaseSettings):
    JWT_SECRET: str = "verysecretkey"
    JWT_ALGORITHM: str = "HS256"
    
    model_config = _base_config

# this will now safely load as long as the .env file is in the root of your project
db_settings = DatabaseSettings()
security_settings = SecuritySettings()