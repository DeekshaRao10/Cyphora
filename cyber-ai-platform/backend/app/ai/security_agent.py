import ollama


def security_ai_agent(
    email,
    ip,
    country,
    risk_score,
):
    prompt = f"""
You are an expert AI cybersecurity SOC agent.

Analyze this login event.

User Email: {email}
IP Address: {ip}
Country: {country}
Risk Score: {risk_score}

Rules:
- High risk suspicious login = BLOCK
- Medium suspicious = ALERT
- Very suspicious behavior = MFA
- Safe login = ALLOW

Respond ONLY in this format:

ACTION: ALLOW/BLOCK/ALERT/MFA
REASON: short reason
EXECUTED: YES/NO
"""

    response = ollama.chat(
        model="deepseek-r1:8b",
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )

    text = response["message"]["content"]

    action = "ALERT"
    reason = "AI analysis unavailable"
    executed = False

    if "ALLOW" in text:
        action = "ALLOW"
        executed = True

    elif "BLOCK" in text:
        action = "BLOCK"
        executed = True

    elif "MFA" in text:
        action = "MFA"
        executed = True

    if "REASON:" in text:
        reason = (
            text.split("REASON:")[-1]
            .split("\n")[0]
            .strip()
        )

    return {
        "action": action,
        "reason": reason,
        "executed": executed,
    }