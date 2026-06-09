import json


class ReasoningEngine:

    def parse_ai_response(
        self,
        ai_response: str
    ) -> dict:
        """
        Safely parse DeepSeek response
        into structured JSON.
        """

        try:

            cleaned_response = (
                ai_response
                .replace(
                    "```json",
                    ""
                )
                .replace(
                    "```",
                    ""
                )
                .strip()
            )

            parsed = json.loads(
                cleaned_response
            )

            return {
                "decision": parsed.get(
                    "decision",
                    "MFA"
                ),
                "confidence": parsed.get(
                    "confidence",
                    0.50
                ),
                "reason": parsed.get(
                    "reason",
                    "Unknown"
                )
            }

        except Exception:

            return {
                "decision": "MFA",
                "confidence": 0.50,
                "reason": (
                    "Could not parse "
                    "AI response"
                )
            }