```python
from datetime import datetime
import numpy as np


class MovieBookingSystem:
    """
    A movie booking system that allows adding movies, booking tickets,
    and checking available movies within a given time range.
    """

    def __init__(self):
        """
        Initialize movies list to store movie information.
        """
        self.movies = []

    def add_movie(self, name, price, start_time, end_time, n):
        """
        Add a new movie into self.movies.

        :param name: str, movie name
        :param price: float, price for one ticket
        :param start_time: str, start time in HH:MM format
        :param end_time: str, end time in HH:MM format
        :param n: int, the size of seats (n*n)
        """
        start_dt = self._parse_time(start_time)
        end_dt = self._parse_time(end_time)
        seats = np.zeros((n, n), dtype=float)
        movie = {
            'name': name,
            'price': price,
            'start_time': start_dt,
            'end_time': end_dt,
            'seats': seats
        }
        self.movies.append(movie)

    def book_ticket(self, name, seats_to_book):
        """
        Book tickets for a movie. Change the seats value in self.movies if book successfully.

        :param name: str, movie name
        :param seats_to_book: list of tuples, representing seats to book [(row1, col1), (row2, col2), ...]
        :return: str, booking status message.
                 "Movie not found." for no such movie.
                 "Booking success." for successfully booking, or "Booking failed." otherwise
        """
        movie = self._find_movie(name)
        if movie is None:
            return "Movie not found."

        seats = movie['seats']
        n_rows, n_cols = seats.shape

        # Validate all seats first
        for row, col in seats_to_book:
            if not (0 <= row < n_rows and 0 <= col < n_cols):
                return "Booking failed."
            if seats[row, col] != 0:
                return "Booking failed."

        # All seats are available, book them
        for row, col in seats_to_book:
            seats[row, col] = 1

        return "Booking success."

    def available_movies(self, start_time, end_time):
        """
        Get a list of available movies within the specified time range.

        :param start_time: str, start time in HH:MM format
        :param end_time: str, end time in HH:MM format
        :return: list of str, names of available movies
        """
        start_dt = self._parse_time(start_time)
        end_dt = self._parse_time(end_time)

        available = []
        for movie in self.movies:
            if movie['start_time'] >= start_dt and movie['end_time'] <= end_dt:
                available.append(movie['name'])
        return available

    @staticmethod
    def _parse_time(time_str):
        """
        Parse a time string in HH:MM format into a datetime object with a fixed date.

        :param time_str: str, time in HH:MM format
        :return: datetime object
        """
        return datetime.strptime(time_str, '%H:%M').replace(year=1900, month=1, day=1)

    def _find_movie(self, name):
        """
        Find a movie by name (case-sensitive).

        :param name: str, movie name
        :return: movie dict or None if not found
        """
        for movie in self.movies:
            if movie['name'] == name:
                return movie
        return None
```