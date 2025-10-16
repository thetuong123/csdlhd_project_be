from pydantic import BaseModel
from typing import Optional
from datetime import date

# class TicketHistoryRequest(BaseModel):
#     ticket_id: Optional[int] = None
#     departure_time: Optional[str] = None
#     route: Optional[str] = None
#     status: Optional[str] = None

# class TicketHistoryResponse(BaseModel):
#     ticket_id: int
#     departure_time: str
#     route: str
#     status: str

class UpdateCustomerRequest(BaseModel):
    id: int
    full_name: Optional[str] = None
    phone_number: Optional[str] = None
    email: Optional[str] = None
    gender: Optional[str] = None
    dob: Optional[date] = None
    career: Optional[str] = None



class UpdateAddressRequest(BaseModel):
    id: int
    customer_id: int
    name: Optional[str] = None
    infor: Optional[str] = None