
from app.services.orchestrator import handle_ticket

test_queries = [
    # Billing (should succeed)
    "How long does refund take?",
    "Can I get my money back?",
    
    # Account (should succeed)
    "I forgot my password",
    "How to reset my login?",
    
    # Technical (should escalate)
    "App crashes when I open settings",
    "Error code XJ-982 unknown failure",
    
    # Edge cases
    "refund login issue crash",
    "???",
    "I need help",
]

for q in test_queries:
    print("\n==============================")
    print("QUERY:", q)
    
    result = handle_ticket(q)
    
    print("CATEGORY:", result["category"])
    print("CONFIDENCE:", result["confidence"])
    print("ESCALATION:", result["escalation"])
    print("RESPONSE:", result["response"])