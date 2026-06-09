from dotenv import load_dotenv
import os

load_dotenv()


class Settings:

    # Database
    DATABASE_URL = os.getenv(
        "DATABASE_URL"
    )

    # JWT
    SECRET_KEY = os.getenv(
        "SECRET_KEY"
    )

    ALGORITHM = os.getenv(
        "ALGORITHM",
        "HS256"
    )

    ACCESS_TOKEN_EXPIRE_MINUTES = int(
        os.getenv(
            "ACCESS_TOKEN_EXPIRE_MINUTES",
            30
        )
    )

    # Ollama
    OLLAMA_HOST = os.getenv(
        "OLLAMA_HOST"
    )

    OLLAMA_MODEL = os.getenv(
        "OLLAMA_MODEL"
    )


settings = Settings()