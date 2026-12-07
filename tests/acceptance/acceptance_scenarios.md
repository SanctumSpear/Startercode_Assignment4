# Acceptance Criteria

The executable version of these scenarios is in `features/booking.feature`
and is run by `test_booking_acceptance.py` (pytest-bdd).

| # | Scenario | Rule | Type | Expected result |
|---|----------|------|------|-----------------|
| 1 | Adult customer (25) books 2 of 20 seats | 4 | Success | Booking succeeds, 18 seats remain |
| 2 | Customer aged exactly 13 books 1 of 10 seats | 1 | Success | Booking succeeds, 9 seats remain |
| 3 | Customer books all 5 remaining seats | 3, 4 | Success | Booking succeeds, 0 seats remain |
| 4 | Customer aged 12 tries to book | 1 | Failure | "Customer does not meet age requirement", seats unchanged |
| 5 | Customer books 0 tickets | 2 | Failure | "Invalid ticket quantity", seats unchanged |
| 6 | Customer books -3 tickets | 2 | Failure | "Invalid ticket quantity", seats unchanged |
| 7 | Customer books 6 tickets when 5 are left | 3 | Failure | "Not enough seats available", seats unchanged |
| 8 | Customer books 1 ticket for a sold out movie | 5 | Failure | "Movie sold out", 0 seats remain |
