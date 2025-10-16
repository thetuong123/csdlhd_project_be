from cassandra.cqlengine import columns
from cassandra.cqlengine.models import Model

class Ticket(Model):
    __keyspace__ = 'qtcsdlhd'
    ticket_id = columns.Integer(primary_key=True)
    customer_id = columns.Integer()
    customer_full_name = columns.Text()
    phone_number = columns.Text()
    email = columns.Text()
    ticket_price = columns.Float()
    booking_time = columns.DateTime()
    paid_by = columns.Text()
    total = columns.Float()
    date_paid = columns.DateTime()
    departure_time = columns.DateTime()
    route_name = columns.Text()
    arrival = columns.Text()
    departure = columns.Text()
    number_plate = columns.Text()
    vehicle_type = columns.Text()
    seat_number = columns.Integer()
    row = columns.Integer()
    floor = columns.Integer()
    num_of_ticket = columns.Integer(),
    status = columns.Integer()