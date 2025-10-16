from fastapi import APIRouter, HTTPException, Query,Depends
from sqlalchemy.orm import Session
from src.postgres import get_db
from src.posgres_history.service import search_tickets
from src.posgres_history.schema import TicketSearchRequest, TicketSearchResponse
router = APIRouter()
from datetime import datetime, date

@router.get("/search_tickets/", response_model=list[TicketSearchResponse])
async def search_tickets_endpoint(
    ticket_id: int = Query(None),
    departure_time: date = Query(None),
    route_name: str = Query(None),
    status: int = Query(None),
    db: Session = Depends(get_db)
):
    request = TicketSearchRequest(
        ticket_id=ticket_id,
        departure_time=departure_time,
        route_name=route_name,
        status=status
    )
    ticket_history = search_tickets(db, request)
    if not ticket_history:
        raise HTTPException(status_code=404, detail="Ticket history not found")
    return ticket_history
