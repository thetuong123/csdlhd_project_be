from sqlalchemy import Column, String, Date, Integer, DateTime, ForeignKey
from .postgres import Base


class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    phone_number = Column(String, unique=True)
    password = Column(String, nullable=True)
    full_name = Column(String, index=True, nullable=True)
    email = Column(String, unique=True, nullable=True)
    gender = Column(String, nullable=True)
    dob = Column(Date, nullable=True)
    career = Column(String, nullable=True)


class Address(Base):
    __tablename__ = "addresses"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), index=True)
    name = Column(String, nullable=True)
    infor = Column(String, nullable=True)


class Route(Base):
    __tablename__ = "routes"

    id = Column(Integer, primary_key=True, index=True)
    departure = Column(String, index=True)
    arrival = Column(String, nullable=True)
    departure_time = Column(Date, nullable=True)


class Station(Base):
    __tablename__ = "stations"

    id = Column(String, primary_key=True, index=True)
    name = Column(String, index=True)


class Stop(Base):
    __tablename__ = "stops"

    route_id = Column(Integer, ForeignKey("routes.id"), index=True, primary_key=True)
    station_id = Column(String, ForeignKey("stations.id"), primary_key=True, index=True)
    time = Column(DateTime, nullable=True)
    order = Column(Integer, nullable=True)


class Vehicle(Base):
    __tablename__ = "vehicles"

    id = Column(Integer, primary_key=True, index=True)
    number_plate = Column(String, nullable=False)
    type = Column(Integer, nullable=True)
    capacity = Column(Integer, nullable=True)


class Schedule(Base):
    __tablename__ = "schedules"

    id = Column(Integer, primary_key=True, index=True)
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"), nullable=False)
    route_id = Column(Integer, ForeignKey("routes.id"), nullable=False)
    departure_time = Column(DateTime, nullable=True)
    arrival_time = Column(DateTime, nullable=True)


class Seat(Base):
    __tablename__ = "seats"

    id = Column(Integer, primary_key=True, index=True)
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"), index=True)
    number = Column(Integer, index=True)
    status = Column(Integer, nullable=True)
    row = Column(Integer, nullable=True)
    floor = Column(Integer, nullable=True)


class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)
    schedule_id = Column(Integer, ForeignKey("schedules.id"), nullable=False)

    booking_time = Column(DateTime, nullable=True)
    price = Column(Integer, nullable=True)


class Payment(Base):
    __tablename__ = "payments"

    customer_id = Column(
        Integer, ForeignKey("customers.id"), primary_key=True, nullable=False
    )
    ticket_id = Column(
        Integer, ForeignKey("tickets.id"), primary_key=True, nullable=False
    )
    total = Column(Integer, nullable=True)
    status = Column(Integer, nullable=True)
    date_paid = Column(DateTime, nullable=True)
