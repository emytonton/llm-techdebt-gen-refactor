```python
import sqlite3
from contextlib import contextmanager
from typing import List, Tuple, Optional, Iterator


class MovieTicketDB:
    """
    A class for managing movie ticket database operations.

    Provides functionality for inserting, searching, and deleting ticket records
    in a SQLite database.
    """

    _TABLE_NAME = "tickets"
    _COLUMNS = ("id", "movie_name", "theater_name", "seat_number", "customer_name")
    _CREATE_TABLE_SQL = f"""
        CREATE TABLE IF NOT EXISTS {_TABLE_NAME} (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            movie_name TEXT NOT NULL,
            theater_name TEXT NOT NULL,
            seat_number TEXT NOT NULL,
            customer_name TEXT NOT NULL
        )
    """
    _INSERT_SQL = f"""
        INSERT INTO {_TABLE_NAME} (movie_name, theater_name, seat_number, customer_name)
        VALUES (?, ?, ?, ?)
    """
    _SEARCH_BY_CUSTOMER_SQL = f"SELECT * FROM {_TABLE_NAME} WHERE customer_name = ?"
    _DELETE_BY_ID_SQL = f"DELETE FROM {_TABLE_NAME} WHERE id = ?"

    def __init__(self, db_name: str) -> None:
        """
        Initialize the MovieTicketDB with the specified database name.

        :param db_name: Path to the SQLite database file.
        """
        self._db_name = db_name
        self._connection: Optional[sqlite3.Connection] = None
        self._connect()
        self.create_table()

    def _connect(self) -> None:
        """Establish a connection to the database."""
        self._connection = sqlite3.connect(self._db_name)
        self._connection.row_factory = sqlite3.Row

    def _ensure_connection(self) -> None:
        """Ensure database connection is active, reconnect if necessary."""
        if self._connection is None:
            self._connect()

    @contextmanager
    def _cursor(self) -> Iterator[sqlite3.Cursor]:
        """
        Context manager for database cursor with automatic commit/rollback.

        :yield: Database cursor.
        :raises sqlite3.Error: If a database error occurs.
        """
        self._ensure_connection()
        cursor = self._connection.cursor()
        try:
            yield cursor
            self._connection.commit()
        except sqlite3.Error:
            self._connection.rollback()
            raise
        finally:
            cursor.close()

    def create_table(self) -> None:
        """
        Create the tickets table if it does not already exist.

        :return: None
        """
        with self._cursor() as cursor:
            cursor.execute(self._CREATE_TABLE_SQL)

    def insert_ticket(
        self,
        movie_name: str,
        theater_name: str,
        seat_number: str,
        customer_name: str
    ) -> None:
        """
        Insert a new ticket record into the database.

        :param movie_name: Name of the movie.
        :param theater_name: Name of the theater.
        :param seat_number: Seat number for the ticket.
        :param customer_name: Name of the customer.
        :return: None
        """
        with self._cursor() as cursor:
            cursor.execute(
                self._INSERT_SQL,
                (movie_name, theater_name, seat_number, customer_name)
            )

    def search_tickets_by_customer(self, customer_name: str) -> List[Tuple]:
        """
        Search for tickets by customer name.

        :param customer_name: Name of the customer to search for.
        :return: List of tuples representing matching ticket records.
        >>> ticket_db = MovieTicketDB(":memory:")
        >>> ticket_db.create_table()
        >>> ticket_db.insert_ticket("Movie A", "Theater 1", "A1", "John Doe")
        >>> result = ticket_db.search_tickets_by_customer("John Doe")
        >>> len(result) == 1
        True
        """
        with self._cursor() as cursor:
            cursor.execute(self._SEARCH_BY_CUSTOMER_SQL, (customer_name,))
            rows = cursor.fetchall()
            return [tuple(row) for row in rows]

    def delete_ticket(self, ticket_id: int) -> None:
        """
        Delete a ticket record by its ID.

        :param ticket_id: ID of the ticket to delete.
        :return: None
        """
        with self._cursor() as cursor:
            cursor.execute(self._DELETE_BY_ID_SQL, (ticket_id,))

    def close(self) -> None:
        """
        Close the database connection.

        :return: None
        """
        if self._connection is not None:
            self._connection.close()
            self._connection = None

    def __enter__(self) -> "MovieTicketDB":
        """Enter the runtime context for the database connection."""
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        """Exit the runtime context and close the connection."""
        self.close()

    def __del__(self) -> None:
        """Destructor to ensure connection is closed."""
        self.close()
```