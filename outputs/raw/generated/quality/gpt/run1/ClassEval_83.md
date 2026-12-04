```python
import sqlite3
from typing import List, Tuple, Dict, Any


class StudentDatabaseProcessor:
    """
    This is a class with database operation, including inserting student information,
    searching for student information by name, and deleting student information by name.
    """

    def __init__(self, database_name: str) -> None:
        """
        Initializes the StudentDatabaseProcessor object with the specified database name.
        :param database_name: str, the name of the SQLite database.
        """
        self.database_name = database_name

    def _get_connection(self) -> sqlite3.Connection:
        """Create and return a database connection."""
        return sqlite3.connect(self.database_name)

    def create_student_table(self) -> None:
        """
        Creates a "students" table in the database if it does not exist already.
        Fields include ID of type int, name of type str, age of type int,
        gender of type str, and grade of type int.
        :return: None
        """
        create_table_sql = """
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                age INTEGER NOT NULL,
                gender TEXT NOT NULL,
                grade INTEGER NOT NULL
            )
        """
        with self._get_connection() as conn:
            conn.execute(create_table_sql)

    def insert_student(self, student_data: Dict[str, Any]) -> None:
        """
        Inserts a new student into the "students" table.
        :param student_data: dict, a dictionary containing the student's information
                             (name, age, gender, grade).
        :return: None
        """
        insert_sql = """
            INSERT INTO students (name, age, gender, grade)
            VALUES (?, ?, ?, ?)
        """
        params = (
            student_data["name"],
            student_data["age"],
            student_data["gender"],
            student_data["grade"]
        )
        with self._get_connection() as conn:
            conn.execute(insert_sql, params)
            conn.commit()

    def search_student_by_name(self, name: str) -> List[Tuple]:
        """
        Searches for a student in the "students" table by their name.
        :param name: str, the name of the student to search for.
        :return: list of tuples, the rows from the "students" table that match the search criteria.
        """
        search_sql = "SELECT * FROM students WHERE name = ?"
        with self._get_connection() as conn:
            cursor = conn.execute(search_sql, (name,))
            return cursor.fetchall()

    def delete_student_by_name(self, name: str) -> None:
        """
        Deletes a student from the "students" table by their name.
        :param name: str, the name of the student to delete.
        :return: None
        """
        delete_sql = "DELETE FROM students WHERE name = ?"
        with self._get_connection() as conn:
            conn.execute(delete_sql, (name,))
            conn.commit()
```