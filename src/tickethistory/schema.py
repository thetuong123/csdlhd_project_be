from pydantic import BaseModel
from typing import Optional
from datetime import date, datetime
class TicketHistoryRequest(BaseModel):
    ticket_id: Optional[int] = None
    departure_time: Optional[date] = None
    route_name: Optional[str] = None
    status: Optional[int] = None

class TicketHistoryResponse(BaseModel):
    ticket_id: Optional[int] = None
    num_of_ticket: Optional[int] = None
    route_name: Optional[str] = None
    departure_time: Optional[datetime] = None
    total: Optional[float] = None
    paid_by:Optional[str] = None
    status: Optional[int] = None

