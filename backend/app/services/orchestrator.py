from app.agents.classifier_agent import classify_query
from app.agents.response_agent import generate_response
from app.services.rag_service import retrieve_context
from app.agents.escalation_agent import should_escalate
from app.core.logger import logger

def calculate_confidence(query: str, context: str) -> float:
    """
    Calculate a confidence score for the generated response.
    """
    # 1. Check for low-quality query (short or symbols)
    # Removing whitespace to check for symbols
    stripped_query = "".join(query.split())
    if len(stripped_query) < 3 or not any(c.isalnum() for c in stripped_query):
        return 0.1
    
    # 2. Check context availability
    has_context = context and context.strip() != "" and context != "No context available."
    
    return 0.8 if has_context else 0.2

def handle_ticket(query: str):
    # Step 1: Classify the query
    category = classify_query(query)
    
    # Step 2: Context (RAG integration)
    context = retrieve_context(query)
    
    # Step 3: Generate the response
    response = generate_response(query, context)
    
    # Step 4: Calculate confidence score
    confidence = calculate_confidence(query, context)
    
    # Step 5: Check if escalation is needed
    escalate = should_escalate(query, response, context)
    
    logger.info(f"Processed ticket - Query: {query} | Category: {category} | Confidence: {confidence} | Escalation: {escalate}")
    
    return {
        "query": query,
        "category": category,
        "context": context,
        "response": response,
        "confidence": confidence,
        "escalation": escalate
    }
