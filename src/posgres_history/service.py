from typing import List
from sqlalchemy.orm import Session
from src.models import Ticket, Schedule, Payment, Customer
from src.posgres_history.schema import TicketSearchRequest, TicketSearchResponse

def search_tickets(db: Session, request: TicketSearchRequest) -> List[TicketSearchResponse]:
    query = db.query(Ticket, Schedule, Payment, Customer)
    query = query.filter(Ticket.customer_id == Customer.id,
                         Ticket.schedule_id == Schedule.id,
                         Ticket.id == Payment.ticket_id)
    
    if request.ticket_id is not None:
        query = query.filter(Ticket.id == request.ticket_id)
    
    if request.departure_time is not None:
        query = query.filter(Schedule.departure_time == request.departure_time)
    
    if request.route_name is not None:
        query = query.filter(Schedule.route_name == request.route_name)
    
    if request.status is not None:
        query = query.filter(Payment.status == request.status)
    
    results = query.all()
    
    ticket_history = []
    for ticket, schedule, payment, customer in results:
        ticket_history.append(TicketSearchResponse(
            ticket_id=ticket.id,
            num_of_ticket=ticket.num_of_ticket,
            route_name=schedule.route_name,
            departure_time=schedule.departure_time,
            total=payment.total,
            paid_by=payment.paid_by,
            status=payment.status
        ))
    
    return ticket_history
