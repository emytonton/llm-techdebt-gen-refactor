```python
import sqlite3
from typing import List, Dict, Optional, Tuple, Any


class DatabaseProcessor:
    """
    This is a class for processing a database, supporting to create tables, insert data into the database,
    search for data based on name, and delete data from the database.
    """

    def __init__(self, database_name: str):
        """
        Initialize database name of database processor
        """
        self.database_name = database_name

    def _get_connection(self) -> sqlite3.Connection:
        """Create and return a database connection."""
        return sqlite3.connect(self.database_name)

    def create_table(self, table_name: str, key1: str, key2: str) -> None:
        """
        Create a new table in the database if it doesn't exist.
        And make id (INTEGER) as PRIMARY KEY, make key1 as TEXT, key2 as INTEGER
        :param table_name: str, the name of the table to create.
        :param key1: str, the name of the first column in the table.
        :param key2: str, the name of the second column in the table.
        >>> db.create_table('user', 'name', 'age')
        """
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                f"""
                CREATE TABLE IF NOT EXISTS {table_name} (
                    id INTEGER PRIMARY KEY,
                    {key1} TEXT,
                    {key2} INTEGER
                )
                """
            )
            conn.commit()

    def insert_into_database(self, table_name: str, data: List[Dict[str, Any]]) -> None:
        """
        Insert data into the specified table in the database.
        :param table_name: str, the name of the table to insert data into.
        :param data: list, a list of dictionaries where each dictionary represents a row of data.
        >>> db.insert_into_database('user', [
                {'name': 'John', 'age': 25},
                {'name': 'Alice', 'age': 30}
            ])
        """
        if not data:
            return

        # Get column names from the first dictionary (assuming all dicts have same keys)
        columns = list(data[0].keys())
        placeholders = ", ".join(["?"] * len(columns))
        columns_str = ", ".join(columns)

        with self._get_connection() as conn:
            cursor = conn.cursor()
            for row in data:
                values = [row[col] for col in columns]
                cursor.execute(
                    f"INSERT INTO {table_name} ({columns_str}) VALUES ({placeholders})",
                    values
                )
            conn.commit()

    def search_database(self, table_name: str, name: str) -> Optional[List[Tuple]]:
        """
        Search the specified table in the database for rows with a matching name.
        :param table_name: str, the name of the table to search.
        :param name: str, the name to search for.
        :return: list, a list of tuples representing the rows with matching name, if any;
                    otherwise, returns None.
        >>> db.search_database('user', 'John')
        [(1, 'John', 25)]
        """
        with self._get_connection() as conn:
            cursor = conn.cursor()
            # We assume the first column after id is the 'name' column (key1)
            cursor.execute(f"SELECT * FROM {table_name} WHERE {self._get_key1_column(table_name)} = ?", (name,))
            results = cursor.fetchall()
            return results if results else None

    def delete_from_database(self, table_name: str, name: str) -> None:
        """
        Delete rows from the specified table in the database with a matching name.
        :param table_name: str, the name of the table to delete rows from.
        :param name: str, the name to match for deletion.
        >>> db.delete_from_database('user', 'John')
        """
        with self._get_connection() as conn:
            cursor = conn.cursor()
            key1_column = self._get_key1_column(table_name)
            cursor.execute(f"DELETE FROM {table_name} WHERE {key1_column} = ?", (name,))
            conn.commit()

    def _get_key1_column(self, table_name: str) -> str:
        """
        Helper method to get the name of the first column (key1) in the table.
        Assumes the table has columns: id, key1, key2.
        """
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(f"PRAGMA table_info({table_name})")
            columns = cursor.fetchall()
            # columns format: (cid, name, type, notnull, dflt_value, pk)
            # We want the column with cid=1 (since cid=0 is id)
            for col in columns:
                if col[0] == 1:  # cid=1 is the first column after id
                    return col[1]
            # Fallback: return the second column name if cid order is not as expected
            return columns[1][1] if len(columns) > 1 else "name"
```