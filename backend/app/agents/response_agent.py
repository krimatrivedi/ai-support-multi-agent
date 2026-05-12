from app.services.llm_service import call_llm

def generate_response(query: str, context: str) -> str:
    """
    Generate a customer support response using the provided context strictly.
    """
    # 1. Quality check for short or nonsensical queries
    stripped_query = "".join(query.split())
    if len(stripped_query) < 5 or not any(c.isalnum() for c in stripped_query):
        return "Could you please provide more details about your issue so I can assist you better?"

    prompt = f"""
You are a customer support AI.

Rules:

1. If context contains partial or related information:
   - Extract the MOST relevant information
   - Do NOT say "context doesn't mention"
   - Provide helpful interpretation

2. If exact answer is missing:
   - Use closest available info from context
   - Then suggest next step (e.g., contact support)

3. Keep answer natural and helpful

4. NEVER say:
   - "context doesn't mention"
   - "I couldn't find" (if context exists)

Context:
{context if context and context.strip() != "" else "No context available."}

User Query:
{query}

Answer:
"""

    response = call_llm(prompt)

    return response.strip()

