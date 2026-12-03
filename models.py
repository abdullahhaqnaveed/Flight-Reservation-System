class Flight:
    def __init__(self, flight_no, origin, destination, date, time, total_seats, price):
        self.flight_no = flight_no
        self.origin = origin
        self.destination = destination
        self.date = date
        self.time = time
        self.total_seats = total_seats
        self.price = price
        self.booked_seats = []

    def available_seats(self):
        return self.total_seats - len(self.booked_seats)

    def book_seat(self, seat_no):
        if seat_no < 1 or seat_no > self.total_seats:
            return False
        if seat_no in self.booked_seats:
            return False
        self.booked_seats.append(seat_no)
        return True

    def cancel_seat(self, seat_no):
        if seat_no in self.booked_seats:
            self.booked_seats.remove(seat_no)
            return True
        return False

    def to_dict(self):
        return {
            "flight_no": self.flight_no,
            "origin": self.origin,
            "destination": self.destination,
            "date": self.date,
            "time": self.time,
            "total_seats": self.total_seats,
            "price": self.price,
            "booked_seats": self.booked_seats,
        }

    @staticmethod
    def from_dict(data):
        flight = Flight(data["flight_no"], data["origin"], data["destination"], data["date"], data["time"], data["total_seats"], data["price"])
        flight.booked_seats = data["booked_seats"]
        return flight


class Passenger:
    def __init__(self, name, cnic, phone):
        self.name = name
        self.cnic = cnic
        self.phone = phone

    def to_dict(self):
        return {"name": self.name, "cnic": self.cnic, "phone": self.phone}

    @staticmethod
    def from_dict(data):
        return Passenger(data["name"], data["cnic"], data["phone"])


class Booking:
    def __init__(self, booking_id, flight_no, passenger, seat_no):
        self.booking_id = booking_id
        self.flight_no = flight_no
        self.passenger = passenger
        self.seat_no = seat_no
        self.status = "Confirmed"

    def cancel(self):
        self.status = "Cancelled"

    def to_dict(self):
        return {
            "booking_id": self.booking_id,
            "flight_no": self.flight_no,
            "passenger": self.passenger.to_dict(),
            "seat_no": self.seat_no,
            "status": self.status,
        }

    @staticmethod
    def from_dict(data):
        booking = Booking(data["booking_id"], data["flight_no"], Passenger.from_dict(data["passenger"]), data["seat_no"])
        booking.status = data["status"]
        return booking
