from fastapi import APIRouter

router = APIRouter()

blocked_ips = []

@router.get("/")
def get_blocked_ips():
    return blocked_ips

@router.post("/block")
def block_ip(ip: str):

    blocked_ips.append(ip)

    return {
        "message": "IP blocked",
        "ip": ip
    }