```python
from datetime import datetime
from typing import List, Tuple, Optional
import numpy as np


class MovieBookingSystem:
    """
    this is a class as movie booking system, which allows to add movies, book tickets and check the available movies within a given time range. 
    """

    def __init__(self):
        """
        Initialize movies contains the information about movies
        >>> system.movies
        [{'name': 'Batman', 'price': 49.9, 'start_time': datetime.datetime(1900, 1, 1, 17, 5), 'end_time': datetime.datetime(1900, 1, 1, 19, 25),
        'seats': array([[0., 0., 0.],
            [0., 0., 0.],
            [0., 0., 0.]])}]
        """
        self.movies = []

    def _parse_time(self, time_str: str) -> datetime:
        """Parse HH:MM time string to datetime object with fixed base date."""
        return datetime.strptime(time_str, "%H:%M")

    def _create_seats_array(self, n: int) -> np.ndarray:
        """Create n x n seats array initialized to zeros."""
        return np.zeros((n, n), dtype=float)

    def _find_movie(self, name: str) -> Optional[dict]:
        """Find movie by exact name match. Returns movie dict or None."""
        for movie in self.movies:
            if movie['name'] == name:
                return movie
        return None

    def add_movie(self, name: str, price: float, start_time: str, end_time: str, n: int) -> None:
        """
        Add a new movie into self.movies
        :param name: str, movie name
        :param price: float, price for one ticket
        :param start_time: str
        :param end_time: str
        :param n: int, the size of seats(n*n)
        >>> system.add_movie('Batman', 49.9, '17:05', '19:25', 3)
        >>> system.movies
        [{'name': 'Batman', 'price': 49.9, 'start_time': datetime.datetime(1900, 1, 1, 17, 5), 'end_time': datetime.datetime(1900, 1, 1, 19, 25),
        'seats': array([[0., 0., 0.],
            [0., 0., 0.],
            [0., 0., 0.]])}]
        """
        movie = {
            'name': name,
            'price': price,
            'start_time': self._parse_time(start_time),
            'end_time': self._parse_time(end_time),
            'seats': self._create_seats_array(n)
        }
        self.movies.append(movie)

    def book_ticket(self, name: str, seats_to_book: List[Tuple[int, int]]) -> str:
        """
        Book tickets for a movie. Change the seats value in self.movies if book successfully.
        :param name: str, movie name
        :param seats_to_book: list of tuples, representing seats to book [(row1, col1), (row2, col2), ...]
        :return: str, booking status message. "Movie not found." for no such movie.
                "Booking success." for successfully booking, or "Booking failed." otherwise
        >>> system.add_movie('Batman', 49.9, '17:05', '19:25', 3)
        >>> system.book_ticket('Batman', [(0, 0), (0, 1)])
        'Booking success.'
        >>> system.book_ticket('Batman', [(0, 0)])
        'Booking failed.'
        >>> system.book_ticket('batman', [(0, 0)])
        'Movie not found.'
        """
        movie = self._find_movie(name)
        if movie is None:
            return "Movie not found."

        seats = movie['seats']
        rows, cols = seats.shape

        # Validate all seats first
        for row, col in seats_to_book:
            if not (0 <= row < rows and 0 <= col < cols):
                return "Booking failed."
            if seats[row, col] != 0:
                return "Booking failed."

        # Book all validated seats
        for row, col in seats_to_book:
            seats[row, col] = 1

        return "Booking success."

    def available_movies(self, start_time: str, end_time: str) -> List[str]:
        """
        Get a list of available movies within the specified time range
        :param start_time: str, start time in HH:MM format
        :param end_time: str, end time in HH:MM format
        :return: list of str, names of available movies
        >>> system.add_movie('Batman', 49.9, '17:05', '19:25', 3)
        >>> system.available_movies('12:00', '22:00')
        ['Batman']
        """
        query_start = self._parse_time(start_time)
        query_end = self._parse_time(end_time)

        return [
            movie['name']
            for movie in self.movies
            if movie['start_time'] >= query_start and movie['end_time'] <= query_end
        ]
```