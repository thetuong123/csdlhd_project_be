from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class TicketRequest(BaseModel):
    customer_id: Optional[int]
    customer_full_name: Optional[str]
    phone_number: Optional[str]
    email: Optional[str]
    ticket_price: Optional[float]
    booking_time: Optional[datetime] = datetime.now()
    paid_by: Optional[str]
    total: Optional[float]
    date_paid: Optional[datetime] = datetime.now()
    departure_time: Optional[datetime]
    route_name: Optional[str]
    arrival: Optional[str]
    departure: Optional[str]
    number_plate: Optional[str]
    vehicle_type: Optional[str]
    seat_number: Optional[int]
    row: Optional[int]
    floor: Optional[int]
    num_of_ticket: Optional[int]
    status: Optional[int]



class TicketResponse(BaseModel):
    ticket_id: int
