import ollama
import json
import re


def is_strong_password(password):
    """
    Password must contain:
    - uppercase
    - lowercase
    - number
    - special character
    - minimum 8 chars
    """

    if len(password) < 8:
        return False

    has_upper = re.search(r"[A-Z]", password)
    has_lower = re.search(r"[a-z]", password)
    has_number = re.search(r"\d", password)
    has_special = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password)

    return (
        has_upper
        and has_lower
        and has_number
        and has_special
    )


def login_agent(email, password, ip, country):

    # Rule-based security validation
    if not is_strong_password(password):
        return {
            "threat_score": 95,
            "decision": "BLOCK",
            "reason": "Weak password. Must contain uppercase, lowercase, number and special character."
        }

    prompt = f"""
You are an AI cybersecurity analyst.

Analyze this login attempt.

Email: {email}
Password Strength: Strong
IP Address: {ip}
Country: {country}

Decide if login is safe or suspicious.

Return ONLY JSON.

Example:
{{
    "threat_score": 25,
    "decision": "ALLOW",
    "reason": "Safe login activity"
}}
"""

    try:
        response = ollama.chat(
            model="phi3:mini",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        ai_text = response["message"]["content"]

        print("RAW AI RESPONSE:")
        print(ai_text)

        json_match = re.search(
            r"\{.*\}",
            ai_text,
            re.DOTALL
        )

        if json_match:
            return json.loads(json_match.group())

        return {
            "threat_score": 50,
            "decision": "REVIEW",
            "reason": "Could not parse AI response"
        }

    except Exception as e:
        print("AI ERROR:", e)

        return {
            "threat_score": 50,
            "decision": "REVIEW",
            "reason": str(e)
        }