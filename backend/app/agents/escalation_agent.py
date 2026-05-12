def should_escalate(query: str, response: str, context: str) -> bool:
    """
    Determine if a ticket should be escalated based on context availability.
    """
    
    # Check if context exists and is not the "No context available" fallback
    has_context = context and context.strip() != "" and context != "No context available."
    
    # Escalate if no context is found, otherwise don't
    return not has_context
