from fastapi import APIRouter, HTTPException,Depends

from src.lookup_ticket.service import get_ticket,read_ticketSQL

from sqlalchemy.orm import Session
from src.postgres import get_db

router = APIRouter()

@router.get("/ticket/")
async def read_ticket(sdt:str, ticket_id: str):
    ticket = get_ticket(sdt, ticket_id)
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket does not exist")
    return ticket

@router.get("/ticketSQL")
async def read_ticket(db: Session = Depends(get_db)):
    result = await read_ticketSQL(db)
    return result
