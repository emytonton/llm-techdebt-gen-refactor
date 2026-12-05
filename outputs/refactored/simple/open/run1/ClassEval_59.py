from datetime import datetime
import numpy as np

class MovieBookingSystem:
    """
    A movie booking system that allows adding movies, booking tickets, 
    and checking available movies within a given time range.
    """

    TIME_FORMAT = '%H:%M'

    def __init__(self):
        """
        Initialize movies list to store movie information.
        """
        self.movies = []

    def _parse_time(self, time_str):
        """
        Helper method to parse time strings into datetime objects.
        """
        return datetime.strptime(time_str, self.TIME_FORMAT)

    def add_movie(self, name, price, start_time, end_time, n):
        """
        Add a new movie into self.movies.
        :param name: str, movie name
        :param price: float, price for one ticket
        :param start_time: str, start time in HH:MM format
        :param end_time: str, end time in HH:MM format
        :param n: int, the size of seats (n*n)
        """
        self.movies.append({
            'name': name,
            'price': price,
            'start_time': self._parse_time(start_time),
            'end_time': self._parse_time(end_time),
            'seats': np.zeros((n, n))
        })

    def book_ticket(self, name, seats_to_book):
        """
        Book tickets for a movie. Change the seats value in self.movies if successful.
        :param name: str, movie name
        :param seats_to_book: list of tuples, representing seats to book [(row1, col1), ...]
        :return: str, booking status message.
        """
        movie = next((m for m in self.movies if m['name'] == name), None)
        if movie is None:
            return "Movie not found."
        
        seats = movie['seats']
        rows, cols = seats.shape

        # Validate all requested seats are within bounds and available before booking
        for r, c in seats_to_book:
            if not (0 <= r < rows and 0 <= c < cols) or seats[r, c] != 0:
                return "Booking failed."
        
        # Mark all requested seats as booked
        for r, c in seats_to_book:
            seats[r, c] = 1.0
            
        return "Booking success."

    def available_movies(self, start_time, end_time):
        """
        Get a list of available movies within the specified time range.
        :param start_time: str, start time in HH:MM format
        :param end_time: str, end time in HH:MM format
        :return: list of str, names of available movies
        """
        st_range = self._parse_time(start_time)
        et_range = self._parse_time(end_time)
        
        return [
            movie['name'] for movie in self.movies 
            if movie['start_time'] >= st_range and movie['end_time'] <= et_range
        ]
