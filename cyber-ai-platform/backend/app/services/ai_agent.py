import ollama


def ai_security_agent(ip, endpoint, attempts):

    prompt = f"""
    IP: {ip}
    Endpoint: {endpoint}
    Attempts: {attempts}

    Risk level?
    Reason?
    Action?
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

        return response["message"]["content"]

    except Exception as e:
        return f"Error: {str(e)}"