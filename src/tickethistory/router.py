from fastapi import APIRouter, HTTPException

from src.tickethistory.schema import TicketHistoryRequest
from src.tickethistory.service import get_ticket_history

router = APIRouter()

from datetime import date, datetime

@router.get("/tickethistory/")
async def get_ticket_history_endpoint(
    ticket_id: int = None,
    departure_time: date = None,
    route_name: str = None,
    status: int = None,
):
    ticket_history = get_ticket_history(
        TicketHistoryRequest(
            ticket_id=ticket_id,
            departure_time=departure_time,
            route_name=route_name,
            status=status,
        )
    )
    if not ticket_history:
        raise HTTPException(status_code=404, detail="Ticket history not found")
    return ticket_history
