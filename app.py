import streamlit as st

from models import Flight, Passenger, Booking
from data_manager import load_flights, save_flights, load_bookings, save_bookings, next_booking_id

st.title("Flight Reservation System")
st.write("Search flights, book tickets, and manage bookings. Data is saved in files.")

menu = st.sidebar.selectbox("Menu", ["View Flights", "Search Flights", "Book a Flight", "My Booking", "Cancel Booking", "Admin - Add Flight"])

flights = load_flights()
bookings = load_bookings()

if menu == "View Flights":
    st.header("All Flights")
    for flight in flights:
        st.write(flight.flight_no, "|", flight.origin, "->", flight.destination, "|", flight.date, flight.time, "| Rs.", flight.price, "| Seats left:", flight.available_seats())

elif menu == "Search Flights":
    st.header("Search Flights")
    origin = st.text_input("From (city)")
    destination = st.text_input("To (city)")
    date = st.date_input("Date")
    if st.button("Search"):
        found = []
        for flight in flights:
            if flight.origin.lower() == origin.strip().lower() and flight.destination.lower() == destination.strip().lower() and flight.date == str(date):
                found.append(flight)
        if not found:
            st.write("No flight found for this route and date.")
        for flight in found:
            st.write(flight.flight_no, "|", flight.time, "| Rs.", flight.price, "| Seats left:", flight.available_seats())

elif menu == "Book a Flight":
    st.header("Book a Flight")
    flight_nos = []
    for flight in flights:
        flight_nos.append(flight.flight_no)
    choice = st.selectbox("Select flight", flight_nos)
    flight = None
    for f in flights:
        if f.flight_no == choice:
            flight = f
    if flight is not None:
        st.write(flight.origin, "->", flight.destination, "|", flight.date, flight.time, "| Rs.", flight.price, "| Seats left:", flight.available_seats())
        name = st.text_input("Passenger name")
        cnic = st.text_input("CNIC")
        phone = st.text_input("Phone")
        seat = st.number_input("Seat number", min_value=1, max_value=flight.total_seats, step=1)
        if st.button("Confirm Booking"):
            if name.strip() == "" or cnic.strip() == "":
                st.write("Please enter passenger name and CNIC.")
            elif flight.book_seat(int(seat)):
                passenger = Passenger(name.strip(), cnic.strip(), phone.strip())
                booking_id = next_booking_id(bookings)
                booking = Booking(booking_id, flight.flight_no, passenger, int(seat))
                bookings.append(booking)
                save_flights(flights)
                save_bookings(bookings)
                st.success("Booking confirmed! Your booking ID is " + booking_id)
            else:
                st.write("That seat is already booked or not valid. Please pick another seat.")

elif menu == "My Booking":
    st.header("My Booking")
    booking_id = st.text_input("Booking ID")
    if st.button("View"):
        found = None
        for b in bookings:
            if b.booking_id == booking_id.strip():
                found = b
        if found is None:
            st.write("No booking found with this ID.")
        else:
            st.write("Booking ID:", found.booking_id)
            st.write("Flight:", found.flight_no)
            st.write("Passenger:", found.passenger.name)
            st.write("Seat:", found.seat_no)
            st.write("Status:", found.status)

elif menu == "Cancel Booking":
    st.header("Cancel Booking")
    booking_id = st.text_input("Booking ID")
    if st.button("Cancel"):
        found = None
        for b in bookings:
            if b.booking_id == booking_id.strip():
                found = b
        if found is None:
            st.write("No booking found with this ID.")
        elif found.status == "Cancelled":
            st.write("This booking is already cancelled.")
        else:
            found.cancel()
            for flight in flights:
                if flight.flight_no == found.flight_no:
                    flight.cancel_seat(found.seat_no)
            save_flights(flights)
            save_bookings(bookings)
            st.success("Booking " + found.booking_id + " cancelled. Seat is free again.")

elif menu == "Admin - Add Flight":
    st.header("Add a New Flight")
    flight_no = st.text_input("Flight number")
    origin = st.text_input("From (city)")
    destination = st.text_input("To (city)")
    date = st.date_input("Date")
    time = st.text_input("Time (HH:MM)")
    total_seats = st.number_input("Total seats", min_value=1, step=1)
    price = st.number_input("Price (Rs.)", min_value=0, step=100)
    if st.button("Add Flight"):
        if flight_no.strip() == "" or origin.strip() == "" or destination.strip() == "":
            st.write("Please fill flight number, origin and destination.")
        else:
            flight = Flight(flight_no.strip().upper(), origin.strip(), destination.strip(), str(date), time.strip(), int(total_seats), int(price))
            flights.append(flight)
            save_flights(flights)
            st.success("Flight " + flight.flight_no + " added.")
