import argparse

from movie_booking import __version__
from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


def run_demo():
    system = BookingSystem()
    movie = Movie("The Batman", 20)
    print(f"Movie Ticket Booking System v{__version__}")
    print(f"Movie: {movie.title} ({movie.available_seats} seats available)\n")

    requests = [
        (Customer("John", 25), 2),
        (Customer("Tim", 10), 1),
        (Customer("Sara", 30), 0),
        (Customer("Mike", 40), 50),
        (Customer("Anna", 19), 18),
        (Customer("Liam", 22), 1),
    ]
    for customer, tickets in requests:
        result = system.book_ticket(customer, movie, tickets)
        status = "OK  " if result["success"] else "FAIL"
        print(f"[{status}] {customer.name} (age {customer.age}) requested {tickets}: "
              f"{result['message']} -> {movie.available_seats} seats left")


def run_single(title, seats, name, age, tickets):
    movie = Movie(title, seats)
    result = BookingSystem().book_ticket(Customer(name, age), movie, tickets)
    print(result["message"])
    print(f"Seats remaining for {movie.title}: {movie.available_seats}")
    return 0 if result["success"] else 1


def main(argv=None):
    parser = argparse.ArgumentParser(prog="movie-booking",
                                     description="Movie ticket booking system")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command")

    sub.add_parser("demo", help="run a sample set of bookings")

    book = sub.add_parser("book", help="book tickets for one customer")
    book.add_argument("--movie", default="The Batman")
    book.add_argument("--seats", type=int, default=20)
    book.add_argument("--name", required=True)
    book.add_argument("--age", type=int, required=True)
    book.add_argument("--tickets", type=int, required=True)

    args = parser.parse_args(argv)
    if args.command == "book":
        return run_single(args.movie, args.seats, args.name, args.age, args.tickets)
    run_demo()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
