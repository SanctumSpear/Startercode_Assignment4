import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from drivers.booking_driver import BookingDriver

scenarios("booking.feature")


@pytest.fixture
def driver():
    return BookingDriver()


@given(parsers.parse("a movie has {seats:d} available seats"))
def movie_with_seats(driver, seats):
    driver.create_movie("The Batman", seats)


@given("a movie is sold out")
def sold_out_movie(driver):
    driver.create_movie("The Batman", 20)
    driver.sell_out_movie()


@given(parsers.parse("a customer is {age:d} years old"))
def customer_with_age(driver, age):
    driver.create_customer("Test Customer", age)


@when(parsers.parse("the customer books {count:d} tickets"))
def customer_books(driver, count):
    driver.book_tickets(count)


@then("the booking is successful")
def booking_successful(driver):
    assert driver.booking_succeeded()


@then(parsers.parse('the booking is rejected because "{reason}"'))
def booking_rejected(driver, reason):
    assert not driver.booking_succeeded()
    assert driver.rejection_reason() == reason


@then(parsers.parse("{seats:d} seats remain available"))
def seats_remaining(driver, seats):
    assert driver.seats_available() == seats
