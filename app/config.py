
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "DocuConvert API"
    app_env: str = "development"
    secret_key: str
    access_token_expire_minutes: int = 10080
    database_url: str

    cors_origins: str = "http://localhost:8081,http://localhost:19006"

    upload_dir: str = "storage/uploads"
    output_dir: str = "storage/outputs"

    # Unlimited free conversions
    free_max_file_mb: int = 5

    # Premium upload limit
    premium_max_file_mb: int = 100

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )

    @property
    def allowed_origins(self):
        return [
            x.strip()
            for x in self.cors_origins.split(",")
            if x.strip()
        ]


settings = Settings()
