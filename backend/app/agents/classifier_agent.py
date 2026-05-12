from app.services.llm_service import call_llm

def classify_query(query: str) -> str:
    prompt = f"""
    Classify the following customer query into one of these categories:
    - billing
    - technical
    - account
    - general

    Only return ONE WORD (category only).

    Query: {query}
    """

    result = call_llm(prompt)

    return result.strip().lower().replace("the category is:", "").strip()