from fastapi import APIRouter
from app.schemas.ticket_schema import TicketRequest
from app.agents.classifier_agent import classify_query
from app.agents.response_agent import generate_response
from app.services.orchestrator import handle_ticket

router = APIRouter()
@router.post("/classify")
def classify_ticket(ticket: TicketRequest):
    category = classify_query(ticket.query)
    return {"query": ticket.query, "category": category}

@router.post("/respond")
def respond_ticket(ticket: TicketRequest):
    response = generate_response(ticket.query)
    return {"query": ticket.query, "response": response}

@router.post("/support")
def support_ticket(ticket: TicketRequest):
    result = handle_ticket(ticket.query)
    return result
