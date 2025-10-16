from pydantic import BaseModel

class Ticket(BaseModel):
    ticket_id: str
    customer_name: str
    phone_number: str  
    departure_time: str
    arrival_time: str
    email: str
    seat_number: str
    ticket_price: str
