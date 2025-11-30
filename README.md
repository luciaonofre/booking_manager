# Project 2 : Booking Manager - CSC1034

## Brief Project Description:
The Booking Manager project consists of 3 main python documents: booking.py, booking_manager.py
and booking_tests.py where classes for the booking of rooms were made and tested. The classes created 
add functionalities to the bookings; for example: adding, removing, editing, and searching bookings, as
well as ensuring no bookings overlap. 

### Testing:
During this project the testing of the program's functionality was done using Unit testing format.

## Project Installation:
For this project please make sure you have the following prerequisites:
- Python 3.8 or later
- Standard libraries: unittest, csv, datetime

## Project Features and Testing:

### Project Features:
- Add Bookings: Add/Reserve rooms for specified durations.
- Remove Bookings: Delete existing reservations.
- Edit Bookings: Modify bookings, ensuring no time overlappings occur.
- Search Bookings:
  - By Room: Find bookings for a specific room. 
  - By Start Time: Find bookings starting at a specific time. 
  - Room Timetable: Find bookings for a given time range.
- Availability Check: Retrieve a list of available rooms for a given time slot and duration.
- Load bookings from a CSV file. 
- Save bookings to a CSV file.


### Testing:
In order to run all the tests for both Booking and Booking Manager please run the following command:

```
python booking_tests.py
  if __name__ == '__main__':
      unittest.main()
```

If it does not run, my sincere apologies, please scroll to the bottom of the booking_tests.py file and underneath
all the code there should be a similar phrase with a green button the press to run all my 19 tests.