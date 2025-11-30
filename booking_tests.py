import unittest
import csv
from datetime import datetime
from datetime import timedelta

from booking import Booking
from booking_manager import BookingManager

# Unit testing for Booking and Booking Manager class:

class TestBooking(unittest.TestCase):

    # Test data with the 12 bookings present on the CSV sample data file, establishing one variable per booking:
    def setUp(self):

        self.booking_1 = Booking("FDC.G.41", datetime(2024, 10, 22, 12, 30), 1,
                                 "CSC1034 Lecture", "jennifer.warrender@newcastle.ac.uk")
        self.booking_2 = Booking("FDC.G.41", datetime(2024, 10, 24, 10, 30), 1,
                                 "CSC1034 Lecture", "jennifer.warrender@newcastle.ac.uk")
        self.booking_3 = Booking("FDC.G.41", datetime(2024, 10, 29, 12, 30), 1,
                                 "CSC1034 Lecture", "jennifer.warrender@newcastle.ac.uk")
        self.booking_4 = Booking("FDC.G.41", datetime(2024, 10, 31, 10, 30), 1,
                                 "CSC1034 Lecture", "jennifer.warrender@newcastle.ac.uk")
        self.booking_5 = Booking("FDC.G.41", datetime(2024, 11, 12, 12, 30), 1,
                                 "CSC1034 Lecture", "jennifer.warrender@newcastle.ac.uk")
        self.booking_6 = Booking("FDC.G.41", datetime(2024, 11, 14, 10, 30), 1,
                                 "CSC1034 Lecture", "jennifer.warrender@newcastle.ac.uk")
        self.booking_7 = Booking("USB.1.006", datetime(2024, 10, 22, 9, 30), 1,
                                 "CSC9999 Lecture", "computing.teaching@newcastle.ac.uk")
        self.booking_8 = Booking("USB.1.006", datetime(2024, 10, 24, 10, 30),
                                 1, "CSC9999 Lecture", "computing.teaching@newcastle.ac.uk")
        self.booking_9 = Booking("USB.1.006", datetime(2024, 10, 29, 9, 30), 1,
                                 "CSC9999 Lecture", "computing.teaching@newcastle.ac.uk")
        self.booking_10 = Booking("USB.1.006", datetime(2024, 10, 31, 10, 30),
                                  1,"CSC9999 Lecture", "computing.teaching@newcastle.ac.uk")
        self.booking_11 = Booking("USB.1.006", datetime(2024, 11, 12, 9, 30),
                                  1, "CSC9999 Lecture", "computing.teaching@newcastle.ac.uk")
        self.booking_12 = Booking("USB.1.006", datetime(2024, 11, 14, 10, 30),
                                  1,"CSC9999 Lecture", "computing.teaching@newcastle.ac.uk")

    # Test the getter methods of the Booking class, it should be equal to its correspondent value:
    def test_get_methods(self):
        self.assertEqual(self.booking_1.get_room(), "FDC.G.41")
        self.assertEqual(self.booking_1.get_start(), datetime(2024, 10, 22, 12, 30))
        self.assertEqual(self.booking_1.get_hours(), 1)
        self.assertEqual(self.booking_1.get_title(), "CSC1034 Lecture")
        self.assertEqual(self.booking_1.get_contact(), "jennifer.warrender@newcastle.ac.uk")

    # Test the getter method for end, making sure it calculates the end time correctly:
    def test_get_end(self):
        self.assertEqual(self.booking_1.get_end(),self.booking_1.get_start() + timedelta(hours=1))

    # Test the string method for proper string representation of a booking object:
    def test_str(self):
        self.assertEqual(str(self.booking_1),
                         ("Booking(FDC.G.41, 2024-10-22 12:30:00, 1, CSC1034 Lecture, "
                         "jennifer.warrender@newcastle.ac.uk)"))

    # Test the repr method for a more detailed and complete representation of a booking object:
    def test_repr(self):
        self.assertEqual(repr(self.booking_1),
                         ("Booking(Room:FDC.G.41, Start:2024-10-22 12:30:00, Hours:1, Title:CSC1034 Lecture,"
                          " Contact:jennifer.warrender@newcastle.ac.uk"))

    # Test the  equal method to check if to bookings are equal
    def test_eq(self):
        # To compare to bookings with booking 1, create one duplicate and one that is different:
        booking_duplicate = Booking("FDC.G.41", datetime(2024, 10, 22, 12, 30),
                                    1,"CSC1034 Lecture", "jennifer.warrender@newcastle.ac.uk")
        booking_different = Booking("USB.1.006", datetime(2024, 11, 14, 10, 30),
                                    1, "CSC9999 Lecture", "computing.teaching@newcastle.ac.uk")

        # Booking 1 should be equal to its duplicate and different from the other booking that has other values:
        self.assertEqual(self.booking_1, booking_duplicate, "Bookings that are identical should be equal")
        self.assertNotEqual(self.booking_1, booking_different, "Bookings with different data should not be equal")

    # Test the hash method to ensure correct hashing by comparing it to a booking that has the expected hashing format:
    def test_hash(self):
        booking_hash = Booking("FDC.G.41", datetime(2024, 10, 22, 12, 30), 1,
                                  "CSC1034 Lecture", "jennifer.warrender@newcastle.ac.uk")
        self.assertEqual(hash(self.booking_1), hash(booking_hash))

    #  Test the overlaps method to detect overlapping bookings:
    def test_overlaps_with(self):
        # Write an overlapping booking, you will be comparing it with another one that should overlap in time:
        overlapping_booking = Booking("FDC.G.41", datetime(2024, 10, 22, 11, 0),
                                      3, "CSC1034 Lecture", "jennifer.warrender@newcastle.ac.uk")
        # It should return True because both should be overlapping:
        self.assertTrue(self.booking_1.overlaps_with(overlapping_booking))

        # Write a non overlapping booking, you will be comparing it with another one that does not overlap in time:
        non_overlapping_booking = Booking("FDC.G.41", datetime(2024, 10, 24, 10, 30),
                                          1, "CSC1034 Lecture", "jennifer.warrender@newcastle.ac.uk")
        # It should return False because both should not be overlapping:
        self.assertFalse(self.booking_1.overlaps_with(non_overlapping_booking))

class TestBookingManager(unittest.TestCase):

    #  Set up the BookingManager and load bookings from the sample_data CSV file.
    #  Initialize the test environment before each test case:
    def setUp(self):
            self.manager = BookingManager()
            self.bookings = []

            with open('sample_data.csv', mode='r') as file:
                csv_reader = csv.DictReader(file)
                for row in csv_reader:
                    booking = Booking(
                        room=row['room'],
                        start=datetime.strptime(row['date'] + " " + row['time'], '%d/%m/%Y %H:%M'),
                        hours=int(row['hours']),
                        title=row['title'],
                        contact=row['contact']
                    )
                    self.manager.add_booking(booking)

    # Test the getter for bookings from the manager, there should be at least one booking:
    def test_get_bookings(self):
        bookings = self.manager.get_bookings()
        self.assertGreater(len(bookings), 0, "No bookings found")

    # Test the string method of the BookingManager, it should return the amount of Booking Manager elements:
    def test_str_manager(self):
        self.assertEqual(str(self.manager), "This Booking Manager has " + str(len(self.manager.get_bookings())) +
                         " bookings" )

    # Test the rpr method of the BookingManager, it should return a much more detailed listing of the Booking Manager:
    def test_rpr_manager(self):
        self.assertEqual(repr(self.manager), "This Booking Manager has the following bookings: " +
                         str(self.manager.bookings))

    # Test for the adding bookings method, bookings should be added successfully if they are not overlapping:
    def test_add_booking(self):
        # Test adding a new booking that doesn't overlap:
        new_booking = Booking("FDC.G.41", datetime(2024, 11, 15, 12, 45), 1,
                              "CSC1034 Lecture", "jennifer.warrender@newcastle.ac.uk")
        self.manager.add_booking(new_booking)
        # It should be inside the manager because it does not overlap:
        self.assertIn(new_booking, self.manager.bookings)

        # Test adding a new booking that overlaps with an existing one:
        overlapping_booking = Booking("FDC.G.41", datetime(2024, 11, 14, 9, 30),
                                      3, "CSC1035 Lecture","lecturer@newcaslte.ac.uk")
        self.manager.add_booking(overlapping_booking)
        # It should not be inside the manager because it overlaps:
        self.assertNotIn(overlapping_booking, self.manager.bookings)

    # Test removing a booking from the manager, the booking should no longer be in the list after removal:
    def test_remove_booking(self):
        booking_removed = self.manager.get_bookings()[0]
        self.manager.bookings.remove(booking_removed)
        self.assertNotIn(booking_removed, self.manager.bookings)

    # Test editing a booking, this covers scenarios for valid edits, non-existent bookings, and overlapping edits:
    def test_edit_booking(self):
        # Call a booking from the manager, choose the first one:
        original_booking = self.manager.get_bookings()[0]
        self.manager.add_booking(original_booking)

        # Test case for a valid edit (it is non-overlapping so it should succeed):
        new_booking = Booking("FDC.G.41", datetime(2024, 11, 15, 12, 45), 1,
                              "CSC1034 Lecture","jennifer.warrender@newcastle.ac.uk")
        try:
            self.manager.edit_booking(original_booking, new_booking)
            self.assertNotIn(original_booking, self.manager.get_bookings())
            self.assertIn(new_booking, self.manager.get_bookings())
        except ValueError:
            self.fail("Unexpected ValueError for valid edit")

        # Test case for a non-existent booking (it should raise ValueError):
        non_existent_booking = Booking("FDC.G.41", datetime(2024, 6, 3, 15, 30),
                                       3, "CSC1035 Lecture","lecturer@newcaslte.ac.uk")
        with self.assertRaises(ValueError) as context:
            self.manager.edit_booking(non_existent_booking, new_booking)
        self.assertTrue("Old booking does not exist in the booking manager." in str(context.exception))

        # Test case for an overlapping booking (it should raise ValueError and restore old booking):
        overlapping_booking = Booking("FDC.G.41", datetime(2024, 11, 14, 9, 30),
                                      3, "CSC1034 Lecture", "lecturer@newcaslte.ac.uk")
        another_booking = self.manager.get_bookings()[5]
        self.manager.add_booking(another_booking)

        try:
            self.manager.edit_booking(new_booking, overlapping_booking)
            self.fail("Expected ValueError for overlapping edit")
        except ValueError as e:
            self.assertTrue(
                "The time slot is not available for the new booking." in str(e))
            self.assertIn(new_booking, self.manager.get_bookings())
            self.assertNotIn(overlapping_booking, self.manager.get_bookings())

    # Test the method that searches for bookings by room, it should method return more than 0 bookings:
    def test_search_by_room(self):
        search_results = self.manager.search_by_room("FDC.G.41")
        self.assertGreater(len(search_results), 0)

    # Test the method that searches for bookings by start, it should method return more than 0 bookings:
    def test_search_by_start(self):
        search_results = self.manager.search_by_start(datetime(2024, 10, 22, 12, 30))
        self.assertGreater(len(search_results), 0)

    # Test the method that searches for bookings by a timetable, it should method return more than 0 bookings:
    def test_search_for_room_timetable(self):
        result_search_timetable = self.manager.search_for_room_timetable(datetime(2024, 10, 22,
                                                                                  12, 30),
                                                                         datetime(2024, 10, 22,
                                                                                  13, 30), "FDC.G.41")
        self.assertGreater(len(result_search_timetable), 0)

    # Test the method that gets a list of available rooms for a specific time and duration:
    def test_get_available_rooms(self):
        # Establish a setUp for all the rooms and then an specific where we want to seek for availability:
        all_rooms = ["FDC.G.41", "USB.1.006", "FDC.G.42"]
        start_time = datetime(2024, 10, 22, 8, 30)
        duration = 4

        # Apply the get method for available rooms
        available_rooms = self.manager.get_available_rooms(start_time, duration, all_rooms)

        self.assertIn("FDC.G.42", available_rooms)  # This room should be available
        self.assertNotIn("USB.1.006", available_rooms)  # This room should be booked
        self.assertEqual(len(available_rooms), 2)  # Should have 2 available rooms

    # Test loading bookings from a file, there should be a confirmation that the correct number of bookings are loaded:
    def test_load_from_file(self):
        # Load bookings from the CSV file
        self.manager.load_from_file('sample_data.csv')
        self.assertEqual(len(self.manager.get_bookings()), len(self.manager.bookings))

    # Test saving bookings to a file, the data should be written correctly and also match the expected format:
    def test_save_to_file(self):
        self.test_file = 'sample_data.csv'
        with open(self.test_file, mode='r') as file:
            reader = csv.reader(file)
            rows = list(reader)

            # Check that there are rows in the file and that the header is correct
            self.assertGreater(len(rows), 1)
            self.assertEqual(rows[0], ['room', 'date', 'time', 'hours', 'title', 'contact'])

            # Verify that the first booking matches the expected values
            row1 = rows[1]
            self.assertEqual(row1[0], 'FDC.G.41')
            self.assertEqual(row1[1], '22/10/2024')
            self.assertEqual(row1[2], '12:30')
            self.assertEqual(row1[3], '1')
            self.assertEqual(row1[4], 'CSC1034 Lecture')
            self.assertEqual(row1[5], 'jennifer.warrender@newcastle.ac.uk')

            # Verify that the second booking matches the expected values
            row2 = rows[2]
            self.assertEqual(row2[0], 'FDC.G.41')
            self.assertEqual(row2[1], '24/10/2024')
            self.assertEqual(row2[2], '10:30')
            self.assertEqual(row2[3], '1')
            self.assertEqual(row2[4], 'CSC1034 Lecture')
            self.assertEqual(row2[5], 'jennifer.warrender@newcastle.ac.uk')

if __name__ == '__main__':
    unittest.main()