Feature: Movie Ticket Booking
  As a cinema customer
  I want to book tickets for a movie
  So that I can reserve seats for a showing

  # Rule 4 - successful bookings reduce the seat count
  Scenario: Adult customer books tickets successfully
    Given a movie has 20 available seats
    And a customer is 25 years old
    When the customer books 2 tickets
    Then the booking is successful
    And 18 seats remain available

  # Rule 1 boundary - 13 is the minimum allowed age
  Scenario: Customer who is exactly 13 can book
    Given a movie has 10 available seats
    And a customer is 13 years old
    When the customer books 1 tickets
    Then the booking is successful
    And 9 seats remain available

  # Rule 3 boundary - booking every remaining seat is allowed
  Scenario: Customer books all of the remaining seats
    Given a movie has 5 available seats
    And a customer is 30 years old
    When the customer books 5 tickets
    Then the booking is successful
    And 0 seats remain available

  # Rule 1
  Scenario: Underage customer cannot book
    Given a movie has 20 available seats
    And a customer is 12 years old
    When the customer books 2 tickets
    Then the booking is rejected because "Customer does not meet age requirement"
    And 20 seats remain available

  # Rule 2
  Scenario: Booking zero tickets is rejected
    Given a movie has 20 available seats
    And a customer is 25 years old
    When the customer books 0 tickets
    Then the booking is rejected because "Invalid ticket quantity"
    And 20 seats remain available

  # Rule 2
  Scenario: Booking a negative number of tickets is rejected
    Given a movie has 20 available seats
    And a customer is 25 years old
    When the customer books -3 tickets
    Then the booking is rejected because "Invalid ticket quantity"
    And 20 seats remain available

  # Rule 3
  Scenario: Booking more tickets than available seats is rejected
    Given a movie has 5 available seats
    And a customer is 25 years old
    When the customer books 6 tickets
    Then the booking is rejected because "Not enough seats available"
    And 5 seats remain available

  # Rule 5
  Scenario: Sold out movie cannot accept bookings
    Given a movie is sold out
    And a customer is 25 years old
    When the customer books 1 tickets
    Then the booking is rejected because "Movie sold out"
    And 0 seats remain available
