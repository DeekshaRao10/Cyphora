from app.services.ai_agent import ai_security_agent


result = ai_security_agent(
    ip="192.168.1.1",
    endpoint="/admin",
    attempts=8
)

print(result)