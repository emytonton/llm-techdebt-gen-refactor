<thought>*   Class Name: `MovieTicketDB`
    *   Purpose: Manage movie ticket information in a SQLite database.
    *   Methods to implement:
        *   `__init__(self, db_name)`: Initialize connection and cursor, call `create_table`.
        *   `create_table(self)`: Create `tickets` table (ID int, movie_name str, theater_name str, seat_number str, customer_name str).
        *   `insert_ticket(self, movie_name, theater_name, seat_number, customer_name)`: Insert a record.
        *   `search_tickets_by_customer(self, customer_name)`: Search by customer name, return list of tuples.
        *   `delete_ticket(self, ticket_id)`: Delete by ID.

    *   `create_table`:
        *   SQL: `CREATE TABLE IF NOT EXISTS tickets (id INTEGER PRIMARY KEY AUTOINCREMENT, movie_name TEXT, theater_name TEXT, seat_number TEXT, customer_name TEXT)`
    *   `insert_ticket`:
        *   SQL: `INSERT INTO tickets (movie_name, theater_name, seat_number, customer_name) VALUES (?, ?, ?, ?)`
        *   Need to commit the transaction.
    *   `search_tickets_by_customer`:
        *   SQL: `SELECT * FROM tickets WHERE customer_name = ?`
        *   Return `self.cursor.fetchall()`.
    *   `delete_ticket`:
        *   SQL: `DELETE FROM tickets WHERE id = ?`
        *   Need to commit the transaction.

    *   PEP 8 compliance.
    *   Avoid SQL injection (use parameterized queries).
    *   Keep methods short.
    *   Ensure the class structure matches the prompt exactly.

    *   `__init__`: `self.connection = sqlite3.connect(db_name)`, `self.cursor = self.connection.cursor()`, `self.create_table()`.
    *   `create_table`: `self.cursor.execute(...)`, `self.connection.commit()`.
    *   `insert_ticket`: `self.cursor.execute(...)`, `self.connection.commit()`.
    *   `search_tickets_by_customer`: `self.cursor.execute(...)`, return `self.cursor.fetchall()`.
    *   `delete_ticket`: `self.cursor.execute(...)`, `self.connection.commit()`.

    *   Class name: `MovieTicketDB` (Correct)
    *   Method names: `__init__`, `create_table`, `insert_ticket`, `search_tickets_by_customer`, `delete_ticket` (Correct)
    *   Signatures: Match (Correct)
    *   Docstrings: Preserved (Correct)
    *   Return types: Match (Correct)</thought>```python
import sqlite3

class MovieTicketDB:
    """
    This is a class for movie database operations, which allows for inserting movie information, 
    searching for movie information by name, and deleting movie information by name.
    """

    def __init__(self, db_name):
        """
        Initializes the MovieTicketDB object with the specified database name.
        :param db_name: str, the name of the SQLite database.
        """
        self.connection = sqlite3.connect(db_name)
        self.cursor = self.connection.cursor()
        self.create_table()

    def create_table(self):
        """
        Creates a "tickets" table in the database if it does not exist already.
        Fields include ID of type int, movie name of type str, theater name of type str, 
        seat number of type str, and customer name of type str
        :return: None
        """
        query = """
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            movie_name TEXT,
            theater_name TEXT,
            seat_number TEXT,
            customer_name TEXT
        )
        """
        self.cursor.execute(query)
        self.connection.commit()

    def insert_ticket(self, movie_name, theater_name, seat_number, customer_name):
        """
        Inserts a new ticket into the "tickets" table.
        :param movie_name: str, the name of the movie.
        :param theater_name: str, the name of the theater.
        :param seat_number: str, the seat number.
        :param customer_name: str, the name of the customer.
        :return: None
        """
        query = "INSERT INTO tickets (movie_name, theater_name, seat_number, customer_name) VALUES (?, ?, ?, ?)"
        self.cursor.execute(query, (movie_name, theater_name, seat_number, customer_name))
        self.connection.commit()

    def search_tickets_by_customer(self, customer_name):
        """
        Searches for tickets in the "tickets" table by customer name.
        :param customer_name: str, the name of the customer to search for.
        :return: list of tuples, the rows from the "tickets" table that match the search criteria.
        >>> ticket_db = MovieTicketDB("ticket_database.db")
        >>> ticket_db.create_table()
        >>> ticket_db.insert_ticket("Movie A", "Theater 1", "A1", "John Doe")
        >>> result = ticket_db.search_tickets_by_customer("John Doe")
        len(result) = 1
        """
        query = "SELECT * FROM tickets WHERE customer_name = ?"
        self.cursor.execute(query, (customer_name,))
        return self.cursor.fetchall()

    def delete_ticket(self, ticket_id):
        """
        Deletes a ticket from the "tickets" table by ticket ID.
        :param ticket_id: int, the ID of the ticket to delete.
        :return: None
        """
        query = "DELETE FROM tickets WHERE id = ?"
        self.cursor.execute(query, (ticket_id,))
        self.connection.commit()
```