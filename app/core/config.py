from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "EthnoBot"
    API_V1_STR: str = "/api/v1"
    SECRET_KEY: str = "change-me-in-production-1234567890"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7

    DATABASE_URL: str = "postgresql+psycopg2://ethnobot:ethnobot@localhost:5432/ethnobot_db"

    class Config:
        env_file = ".env"

settings = Settings()