```python
from datetime import datetime
import numpy as np

class MovieBookingSystem:
    """
    this is a class as movie booking system, which allows to add movies, book tickets and check the available movies within a given time range. 
    """

    def __init__(self):
        """
        Initialize movies contains the information about movies
        """
        self.movies = []

    def add_movie(self, name, price, start_time, end_time, n):
        """
        Add a new movie into self.movies
        :param name: str, movie name
        :param price: float, price for one ticket
        :param start_time: str
        :param end_time: str
        :param n: int, the size of seats(n*n)
        """
        parsed_start = datetime.strptime(start_time, '%H:%M').replace(year=1900, month=1, day=1)
        parsed_end = datetime.strptime(end_time, '%H:%M').replace(year=1900, month=1, day=1)
        
        movie = {
            'name': name,
            'price': price,
            'start_time': parsed_start,
            'end_time': parsed_end,
            'seats': np.zeros((n, n))
        }
        self.movies.append(movie)

    def book_ticket(self, name, seats_to_book):
        """
        Book tickets for a movie. Change the seats value in self.movies if book successfully.
        :param name: str, movie name
        :param seats_to_book: list of tuples, representing seats to book [(row1, col1), (row2, col2), ...]
        :return: str, booking status message. "Movie not found." for no such movie.
                "Booking success." for successfully booking, or "Booking failed." otherwise
        """
        movie = next((m for m in self.movies if m['name'] == name), None)
        if not movie:
            return "Movie not found."

        seats = movie['seats']
        
        # Check if any requested seat is already booked or out of bounds
        for r, c in seats_to_book:
            if not (0 <= r < seats.shape[0] and 0 <= c < seats.shape[1]):
                return "Booking failed."
            if seats[r, c] == 1.0:
                return "Booking failed."

        # Book the seats
        for r, c in seats_to_book:
            seats[r, c] = 1.0

        return "Booking success."

    def available_movies(self, start_time, end_time):
        """
        Get a list of available movies within the specified time range
        :param start_time: str, start time in HH:MM format
        :param end_time: str, end time in HH:MM format
        :return: list of str, names of available movies
        """
        query_start = datetime.strptime(start_time, '%H:%M').replace(year=1900, month=1, day=1)
        query_end = datetime.strptime(end_time, '%H:%M').replace(year=1900, month=1, day=1)

        available = []
        for movie in self.movies:
            # Check if the movie falls within the given time range
            if movie['start_time'] >= query_start and movie['end_time'] <= query_end:
                available.append(movie['name'])

        return available
```