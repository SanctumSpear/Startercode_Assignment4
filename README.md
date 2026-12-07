# Movie Ticket Booking System

CSCN73010 Assignment 4 - packaging and automated acceptance testing.

## Project layout

```
src/movie_booking/        application package (Movie, Customer, BookingSystem, CLI)
drivers/booking_driver.py application driver layer used by the acceptance tests
tests/unit/               unit tests
tests/acceptance/         Given/When/Then acceptance tests (pytest-bdd)
  features/booking.feature
  test_booking_acceptance.py
pyproject.toml            build + project configuration
dist/                     generated .tar.gz and .whl
```

## Business rules

1. Customers must be at least 13 years old to book tickets.
2. Ticket quantity must be greater than zero.
3. Customers cannot book more tickets than available seats.
4. Successful bookings reduce the available seat count.
5. Sold-out movies cannot accept additional bookings.

## Packaging (Windows PowerShell)

Set up a development environment and install the build tool:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install build
```

Build the source distribution and the wheel:

```powershell
python -m build
```

This creates:

- `dist/movie_booking_system-1.0.0.tar.gz` (source distribution)
- `dist/movie_booking_system-1.0.0-py3-none-any.whl` (wheel)

Check the artifacts:

```powershell
Get-ChildItem dist
tar -tzf dist\movie_booking_system-1.0.0.tar.gz
```

## Installing in a clean environment

```powershell
deactivate
python -m venv C:\temp\clean-env
C:\temp\clean-env\Scripts\Activate.ps1
pip install dist\movie_booking_system-1.0.0-py3-none-any.whl
pip show movie-booking-system
```

The source distribution can be installed the same way:

```powershell
pip install dist\movie_booking_system-1.0.0.tar.gz
```

## Running the application

The package installs a `movie-booking` command:

```powershell
movie-booking --version
movie-booking demo
movie-booking book --name John --age 25 --tickets 2
movie-booking book --name Tim --age 10 --tickets 1
```

It can also be run as a module with `python -m movie_booking demo`.

## Running the tests

```powershell
pip install -e ".[test]"
pytest -v
```

Only the acceptance tests:

```powershell
pytest tests/acceptance -v
```
