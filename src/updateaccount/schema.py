from pydantic import BaseModel
from typing import Optional
from datetime import date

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
