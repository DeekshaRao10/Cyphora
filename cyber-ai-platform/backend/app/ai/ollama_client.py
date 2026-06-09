import requests

from app.core.config import (
    settings
)


class OllamaClient:

    def generate(
        self,
        prompt: str
    ):

        try:

            response = requests.post(
                f"{settings.OLLAMA_HOST}/api/chat",
                json={
                    "model": (
                        settings
                        .OLLAMA_MODEL
                    ),
                    "messages": [
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],
                    "stream": False
                },
                timeout=60
            )

            response.raise_for_status()

            return response.json()

        except Exception as e:

            return {
                "error": str(e)
            }