from groq import Groq
from app.core.settings import settings

client = Groq(api_key=settings.GROQ_API_KEY)  # reuse same env variable

def call_llm(prompt: str) -> str:
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are an AI assistant for customer support classification."},
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    return response.choices[0].message.content