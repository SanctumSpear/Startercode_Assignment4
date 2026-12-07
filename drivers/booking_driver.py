from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


class BookingDriver:
    """Application driver used by the acceptance tests.

    The step definitions only talk to this class, using business language
    (a movie with N seats, a customer of a given age, book N tickets).
    How the system is actually called lives here, so if the BookingSystem
    API changes only this file needs to be updated.
    """

    def __init__(self):
        self.system = BookingSystem()
        self.movie = None
        self.customer = None
        self.result = None

    def create_movie(self, title, seats):
        self.movie = Movie(title, seats)

    def create_customer(self, name, age):
        self.customer = Customer(name, age)

    def sell_out_movie(self):
        self.movie.available_seats = 0

    def book_tickets(self, count):
        self.result = self.system.book_ticket(self.customer, self.movie, count)
        return self.result

    def booking_succeeded(self):
        return self.result is not None and self.result["success"]

    def rejection_reason(self):
        return self.result["message"]

    def seats_available(self):
        return self.movie.available_seats
