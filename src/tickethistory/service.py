from typing import List
from .schema import TicketHistoryRequest, TicketHistoryResponse
from cassandra.query import SimpleStatement
from src.cassandra import connect_to_cassandra
from datetime import timedelta  # Import timedelta to add one day to the date

session = connect_to_cassandra()

def get_ticket_history(request: TicketHistoryRequest):
    conditions = []
    if request.ticket_id is not None:
        conditions.append(f"ticket_id = {request.ticket_id}")

    if request.departure_time is not None:
        # Assuming departure_time is a timestamp or date type column
        formatted_date = request.departure_time.strftime('%Y-%m-%d')

        # Add one day to the formatted date
        next_day = request.departure_time + timedelta(days=1)
        next_day_formatted = next_day.strftime('%Y-%m-%d')

        # Use the next day in the condition
        conditions.append(f"departure_time >= '{formatted_date}' AND departure_time < '{next_day_formatted}'")

    if request.route_name is not None:
        conditions.append(f"route_name = '{request.route_name}'")

    if request.status is not None:
        conditions.append(f"status = {request.status}")

    query = "SELECT ticket_id, num_of_ticket , route_name, departure_time, total, paid_by, status FROM ticket"
    if conditions:
        query += " WHERE " + " AND ".join(conditions) + " ALLOW FILTERING;"
    print(query)
    statement = SimpleStatement(query)
    rows = session.execute(statement)

    ticket_history = []
    for row in rows:
        ticket_history.append(TicketHistoryResponse(
            ticket_id=row["ticket_id"],
            departure_time=row["departure_time"],
            route_name=row["route_name"],
            status=row["status"],
            num_of_ticket=row["num_of_ticket"],
            total=row["total"],
            paid_by=row["paid_by"]

        ))

    return ticket_history
