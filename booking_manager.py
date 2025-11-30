import csv
from booking import Booking
from datetime import datetime

class BookingManager:

    # Initialize the BookingManager class with a list of Bookings
    def __init__(self, bookings=None):
        if bookings is None:
            self.bookings = [] # Empty list if there are no existing bookings
        else:
            self.bookings = bookings # If bookings are provided use the provided list

    # Getter method in order to retrieve all the existing bookings
    def get_bookings(self):
        return self.bookings

    # String representation method for the display of the number of BookingManager elements
    def __str__(self):
        return f"This Booking Manager has {len(self.bookings)} bookings"

    # An official string representation method for a detailed view of the list of existing bookings
    def __repr__(self):
        return f"This Booking Manager has the following bookings: {self.bookings}"

    # Method to add a new booking if it doesn't overlap with existing bookings
    def add_booking(self, booking):
        for existing_booking in self.bookings:
            # Check if there is an overlap and if so, return False with a print statement
            if booking.overlaps_with(existing_booking):
                print("Unable to book room now, booking overlaps with another one.")
                return False

        self.bookings.append(booking) # Append the booking if there are no overlaps found
        return True

    # Method to remove an existing booking
    def remove_booking(self, booking):
        self.bookings.remove(booking)

    # Method to edit an existing booking and replace it with the new edited one
    def edit_booking(self, old_booking, new_booking):
        if old_booking not in self.bookings:
            raise ValueError("Old booking does not exist in the booking manager.")

        # Remove the old booking a moment just to make an availability check
        self.bookings.remove(old_booking)

        # Make sure that the new edited booking does not overlap with an already existing booking
        if not any(existing_booking.overlaps_with(new_booking) for existing_booking in self.bookings):
            self.bookings.append(new_booking) # If there are no overlaps append it (replacing it by the old one)
        else:
            # If it did overlap then you will be unable to add this new edited booking
            self.bookings.append(old_booking) # Add back the previous old booking
            # Display message to raise an error with the new edit
            raise ValueError("The time slot is not available for the new booking.")

    # Method to search a booking just by its room
    def search_by_room(self, room):
        return [existing_booking for existing_booking in self.bookings if existing_booking.get_room() == room]

    # Method to search a booking just by its start time
    def search_by_start(self, start):
        return [existing_booking for existing_booking in self.bookings if existing_booking.get_start() == start]

    # Method to search a booking by the date range of its starting time to its ending time
    def search_for_room_timetable(self, date_from, date_to, room):
        return [existing_booking for existing_booking in self.bookings if existing_booking.get_room() == room and
                date_from <= existing_booking.get_start() <= date_to]

    # Method to get available rooms, assuming all available rooms are the ones not in the not available set:
    def get_available_rooms(self, start, hours, all_rooms):
        # Create a set of rooms that are not available due to overlapping bookings:
        not_available_rooms = {existing_booking.get_room() for existing_booking in self.bookings if
                               existing_booking.overlaps_with(Booking("", start, hours, "", ""))}
        # Return all rooms that are not in the set of unavailable rooms (aka: the available rooms)
        return [room for room in all_rooms if room not in not_available_rooms]

    # Load bookings from a CSV file:
    def load_from_file(self, csv_file):
        with open(csv_file, mode='r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                # Access the booking details and values by row:
                room = row['room']
                date = datetime.strptime(row['date'], "%d/%m/%Y")
                time = datetime.strptime(row['time'], "%H:%M").time()

                # Combine date and time to make datetime start:
                start = datetime.combine(date, time)

                hours = int(row['hours'])
                title = row['title']
                contact = row['contact']

                # Create a formatted booking object and append it to the bookings list
                formatted_booking = Booking(room, start, hours, title, contact)
                self.bookings.append(formatted_booking)

    # Save bookings to a CSV file:
    def save_to_file(self, file_name):
        # Define the header for the CSV file
        fieldnames = ['room', 'start', 'hours', 'title', 'contact']

        with open(file_name, mode='w', newline='') as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

            # Write the header in the CSV file
            writer.writeheader()

            # Write each booking's data to the file
            for booking in self.bookings:
                # Extract the date and time components from the booking's start datetime
                start_date = booking.get_start().date()
                start_time = booking.get_start().time()

                # Format the start datetime as 'DD/MM/YYYY HH:MM':
                formatted_start = f"{start_date.strftime('%d/%m/%Y')} {start_time.strftime('%H:%M')}"

                # Prepare the data dictionary for writing:
                booking_data = {
                    'room': booking.get_room(),
                    'start': formatted_start,
                    'hours': booking.get_hours(),
                    'title': booking.get_title(),
                    'contact': booking.get_contact(),
                }

                # Write the booking data as a row in the CSV:
                writer.writerow(booking_data)
