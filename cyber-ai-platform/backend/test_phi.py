import ollama


response = ollama.chat(
    model="phi3:mini",
    messages=[
        {
            "role": "user",
            "content": "Hello, are you working?"
        }
    ]
)

print(response["message"]["content"])