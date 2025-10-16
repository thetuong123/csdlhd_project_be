from typing import List
from datetime import datetime
from src.ticket.model import Ticket
from src.cassandra import connect_to_cassandra
from src.mongo import collection
session = connect_to_cassandra()
def count_tickets():
    return Ticket.objects.count()

def book_ticket(body: dict):
    count = count_tickets()
    count = count + 1
    ticket = Ticket(
        ticket_id=count,
        customer_id=body['customer_id'],
        customer_full_name=body['customer_full_name'],
        phone_number=body['phone_number'],
        email=body['email'],
        ticket_price=body['ticket_price'],
        booking_time=body['booking_time'],
        paid_by=body['paid_by'],
        total=body['total'],
        date_paid=body['date_paid'],
        departure_time=body['departure_time'],
        route_name=body['route_name'],
        arrival=body['arrival'],
        departure=body['departure'],
        number_plate=body['number_plate'],
        vehicle_type=body['vehicle_type'],
        seat_number=body['seat_number'],
        row=body['row'],
        floor=body['floor'],
        num_of_ticket=body['num_of_ticket'],
        status=body['status'],
    )
    ticket.save()
    mongo_data = {
        "arrival_time": datetime(datetime.now().year, 5, 30),
        "customer_name": body['customer_full_name'],
        "departure_time": body['departure_time'],
        "email": body['email'],
        "phone_number": body['phone_number'],
        "seat_number": str(body['seat_number']),
        "ticket_id": str(count),
        "ticket_price": str(body['ticket_price']),
    }
    collection.insert_one(mongo_data)
    return {"ticket_id":count}

def update_status(ticket_id:int):
    ticket = Ticket.objects(ticket_id=ticket_id).first()
    ticket.status = 4
    ticket.save()
    return {"ticket_id":ticket_id}
    
    