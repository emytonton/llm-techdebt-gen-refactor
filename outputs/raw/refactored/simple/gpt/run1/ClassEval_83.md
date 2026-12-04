```python
import sqlite3
from typing import Dict, List, Tuple, Any

class StudentDatabaseProcessor:
    """
    Handles database operations for student records including creation, insertion, search, and deletion.
    """

    _TABLE_NAME = "students"
    _COLUMNS = ("id", "name", "age", "gender", "grade")
    _CREATE_TABLE_SQL = f"""
        CREATE TABLE IF NOT EXISTS {_TABLE_NAME} (
            {_COLUMNS[0]} INTEGER PRIMARY KEY AUTOINCREMENT,
            {_COLUMNS[1]} TEXT NOT NULL,
            {_COLUMNS[2]} INTEGER NOT NULL,
            {_COLUMNS[3]} TEXT NOT NULL,
            {_COLUMNS[4]} INTEGER NOT NULL
        )
    """
    _INSERT_SQL = f"INSERT INTO {_TABLE_NAME} ({', '.join(_COLUMNS[1:])}) VALUES (?, ?, ?, ?)"
    _SEARCH_SQL = f"SELECT * FROM {_TABLE_NAME} WHERE name = ?"
    _DELETE_SQL = f"DELETE FROM {_TABLE_NAME} WHERE name = ?"

    def __init__(self, database_name: str) -> None:
        """
        Initialize the processor with a database name.

        Args:
            database_name: Path to the SQLite database file.
        """
        self.database_name = database_name

    def create_student_table(self) -> None:
        """
        Create the students table if it doesn't exist.
        """
        self._execute_write(self._CREATE_TABLE_SQL)

    def insert_student(self, student_data: Dict[str, Any]) -> None:
        """
        Insert a new student record.

        Args:
            student_data: Dictionary with keys 'name', 'age', 'gender', 'grade'.
        """
        params = (
            student_data["name"],
            student_data["age"],
            student_data["gender"],
            student_data["grade"],
        )
        self._execute_write(self._INSERT_SQL, params)

    def search_student_by_name(self, name: str) -> List[Tuple[Any, ...]]:
        """
        Search for students by name.

        Args:
            name: Student name to search for.

        Returns:
            List of matching student records as tuples.
        """
        return self._execute_read(self._SEARCH_SQL, (name,))

    def delete_student_by_name(self, name: str) -> None:
        """
        Delete student records by name.

        Args:
            name: Name of student(s) to delete.
        """
        self._execute_write(self._DELETE_SQL, (name,))

    def _execute_write(self, sql: str, params: Tuple = ()) -> None:
        """Execute a write operation (INSERT, UPDATE, DELETE, CREATE)."""
        with sqlite3.connect(self.database_name) as conn:
            cursor = conn.cursor()
            cursor.execute(sql, params)
            conn.commit()

    def _execute_read(self, sql: str, params: Tuple = ()) -> List[Tuple[Any, ...]]:
        """Execute a read operation (SELECT) and return all results."""
        with sqlite3.connect(self.database_name) as conn:
            cursor = conn.cursor()
            cursor.execute(sql, params)
            return cursor.fetchall()
```