from fastapi import APIRouter, Request
from app.ai.brain import login_agent

router = APIRouter()


@router.post("/login")
async def login(request: Request):

    body = await request.json()

    email = body.get("email")
    password = body.get("password")

    ip = request.client.host
    country = "India"

    ai_result = login_agent(
        email=email,
        password=password,
        ip=ip,
        country=country
    )

    return {
        "email": email,
        "ip": ip,
        "country": country,
        "threat_score": ai_result.get("threat_score"),
        "decision": ai_result.get("decision"),
        "reason": ai_result.get("reason"),
        "executed": "YES"
    }