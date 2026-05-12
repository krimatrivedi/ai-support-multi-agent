

from app.services.rag_service import retrieve_context

query = "How long does refund take?"
context = retrieve_context(query)

print("\n--- QUERY ---")
print(query)

print("\n--- RETRIEVED CONTEXT ---")
print(context)