```python
import sqlite3
from typing import List, Tuple, Optional


class BookManagementDB:
    """
    This is a database class as a book management system, used to handle the operations of adding, removing, updating, and searching books.
    """

    _CREATE_TABLE_SQL = '''
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            availability INTEGER NOT NULL DEFAULT 1
        )
    '''
    _ADD_BOOK_SQL = "INSERT INTO books (title, author, availability) VALUES (?, ?, 1)"
    _REMOVE_BOOK_SQL = "DELETE FROM books WHERE id = ?"
    _BORROW_BOOK_SQL = "UPDATE books SET availability = 0 WHERE id = ?"
    _RETURN_BOOK_SQL = "UPDATE books SET availability = 1 WHERE id = ?"
    _SEARCH_BOOKS_SQL = "SELECT * FROM books"

    def __init__(self, db_name: str) -> None:
        """
        Initializes the class by creating a database connection and cursor, 
        and creates the book table if it does not already exist
        :param db_name: str, the name of db file
        """
        self._connection: Optional[sqlite3.Connection] = sqlite3.connect(db_name)
        self._cursor: Optional[sqlite3.Cursor] = self._connection.cursor()
        self.create_table()

    def __enter__(self) -> 'BookManagementDB':
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        self._close()

    def _close(self) -> None:
        """Closes the database connection and cursor if they are open."""
        if self._cursor:
            self._cursor.close()
            self._cursor = None
        if self._connection:
            self._connection.close()
            self._connection = None

    def __del__(self) -> None:
        self._close()

    def create_table(self) -> None:
        """
        Creates the book table in the database if it does not already exist.
        >>> book_db = BookManagementDB("test.db")
        >>> book_db.create_table()
        """
        self._cursor.execute(self._CREATE_TABLE_SQL)
        self._connection.commit()

    def _execute_write(self, sql: str, params: tuple) -> None:
        """Executes a write operation (INSERT, UPDATE, DELETE) and commits."""
        self._cursor.execute(sql, params)
        self._connection.commit()

    def _execute_read(self, sql: str, params: tuple = ()) -> List[Tuple]:
        """Executes a read operation (SELECT) and returns all results."""
        self._cursor.execute(sql, params)
        return self._cursor.fetchall()

    def add_book(self, title: str, author: str) -> None:
        """
        Adds a book to the database with the specified title and author, 
        setting its availability to 1 as free to borrow.
        :param title: str, book title
        :param author: str, author name
        >>> book_db = BookManagementDB("test.db")
        >>> book_db.create_table()
        >>> book_db.add_book('book1', 'author')
        """
        self._execute_write(self._ADD_BOOK_SQL, (title, author))

    def remove_book(self, book_id: int) -> None:
        """
        Removes a book from the database based on the given book ID.
        :param book_id: int
        >>> book_db = BookManagementDB("test.db")
        >>> book_db.remove_book(1)
        """
        self._execute_write(self._REMOVE_BOOK_SQL, (book_id,))

    def borrow_book(self, book_id: int) -> None:
        """
        Marks a book as borrowed in the database based on the given book ID.
        :param book_id: int
        >>> book_db = BookManagementDB("test.db")
        >>> book_db.borrow_book(1)
        """
        self._execute_write(self._BORROW_BOOK_SQL, (book_id,))

    def return_book(self, book_id: int) -> None:
        """
        Marks a book as returned in the database based on the given book ID.
        :param book_id: int
        >>> book_db = BookManagementDB("test.db")
        >>> book_db.return_book(1)
        """
        self._execute_write(self._RETURN_BOOK_SQL, (book_id,))

    def search_books(self) -> List[Tuple]:
        """
        Retrieves all books from the database and returns their information.
        :return books: list[tuple], the information of all books in database
        >>> book_db.search_books()
        [(1, 'book1', 'author', 1)]
        """
        return self._execute_read(self._SEARCH_BOOKS_SQL)
```