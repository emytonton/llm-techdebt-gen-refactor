```python
import sqlite3
from contextlib import contextmanager

class BookManagementDB:
    """
    This is a database class as a book management system, used to handle the operations of adding, removing, updating, and searching books.
    """

    def __init__(self, db_name):
        """
        Initializes the class by creating a database connection and cursor, 
        and creates the book table if it does not already exist
        :param db_name: str, the name of db file
        """
        self.db_name = db_name
        self.create_table()

    @contextmanager
    def _get_cursor(self):
        """Context manager for handling database connections and transactions safely."""
        with sqlite3.connect(self.db_name) as connection:
            cursor = connection.cursor()
            yield cursor
            connection.commit()

    def create_table(self):
        """
        Creates the book table in the database if it does not already exist.
        >>> book_db = BookManagementDB("test.db")
        >>> book_db.create_table()
        """
        with self._get_cursor() as cursor:
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS books (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    author TEXT NOT NULL,
                    available INTEGER NOT NULL DEFAULT 1
                )
            ''')

    def add_book(self, title, author):
        """
        Adds a book to the database with the specified title and author, 
        setting its availability to 1 as free to borrow.
        :param title: str, book title
        :param author: str, author name
        >>> book_db = BookManagementDB("test.db")
        >>> book_db.create_table()
        >>> book_db.add_book('book1', 'author')
        """
        with self._get_cursor() as cursor:
            cursor.execute('''
                INSERT INTO books (title, author, available)
                VALUES (?, ?, 1)
            ''', (title, author))

    def remove_book(self, book_id):
        """
        Removes a book from the database based on the given book ID.
        :param book_id: int
        >>> book_db = BookManagementDB("test.db")
        >>> book_db.remove_book(1)
        """
        with self._get_cursor() as cursor:
            cursor.execute('''
                DELETE FROM books WHERE id = ?
            ''', (book_id,))

    def borrow_book(self, book_id):
        """
        Marks a book as borrowed in the database based on the given book ID.
        :param book_id: int
        >>> book_db = BookManagementDB("test.db")
        >>> book_db.borrow_book(1)
        """
        self._update_availability(book_id, available=0)

    def return_book(self, book_id):
        """
        Marks a book as returned in the database based on the given book ID.
        :param book_id: int
        >>> book_db = BookManagementDB("test.db")
        >>> book_db.return_book(1)
        """
        self._update_availability(book_id, available=1)

    def _update_availability(self, book_id, available):
        """Helper method to update book availability status."""
        with self._get_cursor() as cursor:
            cursor.execute('''
                UPDATE books SET available = ? WHERE id = ?
            ''', (available, book_id))

    def search_books(self):
        """
        Retrieves all books from the database and returns their information.
        :return books: list[tuple], the information of all books in database
        >>> book_db.search_books()
        [(1, 'book1', 'author', 1)]
        """
        with sqlite3.connect(self.db_name) as connection:
            cursor = connection.cursor()
            cursor.execute('''
                SELECT id, title, author, available FROM books
            ''')
            return cursor.fetchall()
```