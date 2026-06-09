from fastapi import APIRouter

router = APIRouter()

alerts = []

@router.get("/")
def get_alerts():
    return alerts

@router.post("/")
def create_alert(alert: dict):
    alerts.append(alert)
    return {
        "message": "Alert created",
        "data": alert
    }