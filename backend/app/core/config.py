from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "CommunityIQ AI API"
    environment: str = "development"

    # CORS
    allowed_origins: list[str] = [
        "http://localhost:3000",
    ]

    # MongoDB Atlas
    mongodb_uri: str = "mongodb://localhost:27017"
    mongodb_db_name: str = "communityiq_ai"

    # Auth (used starting Module 2)
    jwt_secret_key: str = "change-me-in-env"
    jwt_algorithm: str = "HS256"
    jwt_expire_minutes: int = 60 * 24

    # Gemini (used starting Module 4)
    gemini_api_key: str = ""

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
