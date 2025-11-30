from datetime import timedelta

class Booking:

    # Initialize the Booking class with the relevant variables (made variables private)
    def __init__(self, room, start, hours, title, contact):
        self.__room = room
        self.__start = start
        self.__hours = hours
        self.__title = title
        self.__contact = contact

    # Assign each Booking variable a getter method
    def get_room(self):
        return self.__room

    def get_start(self):
        return self.__start

    def get_hours(self):
        return self.__hours

    def get_title(self):
        return self.__title

    def get_contact(self):
        return self.__contact

    # Getter method for end, which calculates the end time of a booking by adding the duration to the start time
    def get_end(self):
        return self.__start + timedelta(hours=self.__hours)

    # String representation method for one Booking
    def __str__(self):
        return f"Booking({self.__room}, {self.__start}, {self.__hours}, {self.__title}, {self.__contact})"

    # An official string representation method for one Booking with a more detailed display of its features
    def __repr__(self):
        return (f"Booking(Room:{self.__room}, Start:{self.__start}, Hours:{self.__hours}, Title:{self.__title}, "
                f"Contact:{self.__contact}")

    # Equality method to check if two bookings are equal to each other
    def __eq__(self, other):
        if isinstance(other, Booking):
            if (self.__room == other.__room and self.__start == other.__start and self.__hours == other.__hours and
                    self.__title == other.__title and self.__contact == other.__contact):
                return True
            else:
                return False

    # Hash method so the objects of this Booking class can be used in set or dictionary formats
    def __hash__(self):
        return hash((self.__room, self.__start, self.__hours, self.__title, self.__contact))

    # Check if two bookings overlap in time, returns True if they overlap, False otherwise
    def overlaps_with(self, other):
        if isinstance(other, Booking):
            return self.__start < other.get_end() and other.get_start() < self.get_end()
        else:
            return False