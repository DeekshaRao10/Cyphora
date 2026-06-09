from fastapi import APIRouter

from app.ai.brain import (
    SecurityBrain
)

router = APIRouter()

brain = SecurityBrain()


@router.get("/test-ai")
def test_ai():

    result = (
        brain
        .analyze_login(
            login_data={
                "user_id":
                "user_123",

                "ip":
                "185.24.2.10",

                "country":
                "Russia"
            },

            anomalies=[
                "NEW_DEVICE",
                "FAILED_ATTEMPTS",
                "IMPOSSIBLE_TRAVEL",
                "MALICIOUS_IP"
            ],

            risk_score=95
        )
    )

    return result