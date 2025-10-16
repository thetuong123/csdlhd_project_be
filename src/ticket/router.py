from fastapi import APIRouter,status, HTTPException
from fastapi.responses import JSONResponse
from src.ticket.schema import TicketRequest, TicketResponse
from src.ticket.service import book_ticket, update_status
router = APIRouter()

@router.post("/ticket", response_model=TicketResponse)
async def create_ticket(body: TicketRequest):

    try:
        ticket_data = book_ticket(body=body.dict())

        return JSONResponse(
            content=TicketResponse(
                **ticket_data
            ).model_dump(exclude_none=True),
            status_code=status.HTTP_200_OK,
        )
    except Exception as e:
        raise HTTPException(
            status_code=e.status_code,
            detail=e.message
        )
    
@router.put("/ticket/{ticket_id}", response_model=TicketResponse)
async def update_ticket(ticket_id: int):
    try:
        ticket_data = update_status(ticket_id)

        return JSONResponse(
            content=TicketResponse(
                **ticket_data
            ).model_dump(exclude_none=True),
            status_code=status.HTTP_200_OK,
        )
    except Exception as e:
        raise HTTPException(
            status_code=e.status_code,
            detail=e.message
        )
    pass