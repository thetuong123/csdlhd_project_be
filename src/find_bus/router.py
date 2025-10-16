from datetime import date
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.find_bus.service import find_bus_service, service_read_all
from src.find_bus.schema import SearchBusRequest
from src.postgres import get_db


router = APIRouter()


@router.get("")
async def find_bus(
    departure: str, arrival: str, departure_time: date, db: Session = Depends(get_db)
):
    result = await find_bus_service(departure, arrival, departure_time, db)

    return result


@router.get("/all")
async def read_all(db: Session = Depends(get_db)):
    result = await service_read_all(db)

    return result


