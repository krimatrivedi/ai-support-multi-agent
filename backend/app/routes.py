from fastapi import APIRouter
from app.schemas.ticket_schema import TicketRequest
from app.agents.classifier_agent import classify_query

router = APIRouter()

@router.get("/health")
def health_check():
    return {"status": "ok"}

@router.post("/classify")
def classify(ticket: TicketRequest):
    category = classify_query(ticket.query)
    return {
        "query": ticket.query,
        "category": category
    }