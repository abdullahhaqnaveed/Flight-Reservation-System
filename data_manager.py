import json
import os

from models import Flight, Booking

DATA_DIR = "data"
FLIGHTS_FILE = os.path.join(DATA_DIR, "flights.json")
BOOKINGS_FILE = os.path.join(DATA_DIR, "bookings.json")


def load_flights():
    if not os.path.exists(FLIGHTS_FILE):
        return seed_flights()
    with open(FLIGHTS_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    flights = []
    for item in data:
        flights.append(Flight.from_dict(item))
    return flights


def save_flights(flights):
    os.makedirs(DATA_DIR, exist_ok=True)
    data = []
    for flight in flights:
        data.append(flight.to_dict())
    with open(FLIGHTS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def load_bookings():
    if not os.path.exists(BOOKINGS_FILE):
        return []
    with open(BOOKINGS_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    bookings = []
    for item in data:
        bookings.append(Booking.from_dict(item))
    return bookings


def save_bookings(bookings):
    os.makedirs(DATA_DIR, exist_ok=True)
    data = []
    for booking in bookings:
        data.append(booking.to_dict())
    with open(BOOKINGS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def seed_flights():
    flights = [
        Flight("PK301", "Lahore", "Karachi", "2026-12-10", "09:00", 60, 15000),
        Flight("PK302", "Karachi", "Lahore", "2026-12-10", "14:00", 60, 15000),
        Flight("PK401", "Lahore", "Islamabad", "2026-12-11", "11:30", 45, 9000),
    ]
    save_flights(flights)
    return flights


def next_booking_id(bookings):
    if not bookings:
        return "BKG-1001"
    last = bookings[-1].booking_id
    number = int(last.split("-")[1]) + 1
    return "BKG-" + str(number)
