from src.mongo import collection
from src.lookup_ticket.schema import Ticket
from sqlalchemy.orm import Session
from src.models import Route,Schedule
from sqlalchemy import extract, cast, Integer

def get_ticket(sdt: str,ticket_id: str):
    # Truy vấn cơ sở dữ liệu để lấy thông tin vé
    data = collection.find({"phone_number": sdt,"ticket_id":ticket_id})
    if data:
        lookup_ticket = []
        for document in data:
            lookup_ticket.append(Ticket(ticket_id = document["ticket_id"],
                          customer_name = document["customer_name"],
                          phone_number = document["phone_number"],
                          departure_time = document["departure_time"],
                          arrival_time = document["arrival_time"],
                          email = document["email"],
                          seat_number = document["seat_number"],
                          ticket_price = document["ticket_price"]
                          ))
        return lookup_ticket
    return None


async def read_ticketSQL(db: Session):
    result = (
        db.query(
            Route.id,
            Route.departure,
            Route.arrival,
            cast(extract("epoch", Schedule.departure_time), Integer).label(
                "departure_time"
            ),
            cast(extract("epoch", Schedule.arrival_time), Integer).label(
                "arrival_time"
            ),
        )
        .join(Schedule, Route.id == Schedule.route_id, isouter=True)
        .order_by(Schedule.departure_time)
        .all()
    )

    response = [row._asdict() for row in result]

    return response

