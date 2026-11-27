import os


class Settings:
    app_name: str = os.getenv("APP_NAME", "fastapi-cicd-demo")
    app_env: str = os.getenv("APP_ENV", "local")
    app_version: str = os.getenv("APP_VERSION", "0.1.0")
    port: int = int(os.getenv("PORT", "8000"))


settings = Settings()
