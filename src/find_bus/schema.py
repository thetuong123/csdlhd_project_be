from pydantic import BaseModel


class SearchBusRequest(BaseModel):
    departure: str
    arrival: str
    date: str
    number_of_tickets: int


class SearchBusResponse(BaseModel):
    route_id: int
    departure: str
    arrival: str
    departure_time: str
    arrival_time: str
