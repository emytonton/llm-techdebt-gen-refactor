import sqlite3
from contextlib import contextmanager

class DatabaseProcessor:
    """
    This is a class for processing a database, supporting to create tables, 
    insert data into the database, search for data based on name, and delete data from the database.
    """

    def __init__(self, database_name):
        """
        Initialize database name of database processor
        """
        self.database_name = database_name

    @contextmanager
    def _connection(self):
        """
        Private helper to manage database connection lifecycle.
        Ensures the connection is closed regardless of success or failure.
        """
        conn = sqlite3.connect(self.database_name)
        try:
            yield conn
        finally:
            conn.close()

    def _get_key1_column_name(self, cursor, table_name):
        """
        Private helper to dynamically identify the name of the first non-ID column (key1).
        """
        cursor.execute(f"PRAGMA table_info({table_name})")
        columns_info = cursor.fetchall()
        # PRAGMA table_info returns (cid, name, type, notnull, dflt_value, pk)
        # Index 0 is 'id', Index 1 is 'key1'
        return columns_info[1][1] if len(columns_info) >= 2 else None

    def create_table(self, table_name, key1, key2):
        """
        Create a new table in the database if it doesn't exist.
        And make id (INTEGER) as PRIMARY KEY, make key1 as TEXT, key2 as INTEGER
        :param table_name: str, the name of the table to create.
        :param key1: str, the name of the first column in the table.
        :param key2: str, the name of the second column in the table.
        >>> db.create_table('user', 'name', 'age')
        """
        query = f"CREATE TABLE IF NOT EXISTS {table_name} (id INTEGER PRIMARY KEY, {key1} TEXT, {key2} INTEGER)"
        with self._connection() as conn:
            with conn:  # Transaction context manager handles commit/rollback
                conn.execute(query)

    def insert_into_database(self, table_name, data):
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

        # Extract column names and prepare SQL placeholders
        columns = data[0].keys()
        cols_str = ", ".join(columns)
        placeholders = ", ".join(["?"] * len(columns))
        values = [tuple(row.values()) for row in data]
        
        query = f"INSERT INTO {table_name} ({cols_str}) VALUES ({placeholders})"
        
        with self._connection() as conn:
            with conn:
                conn.executemany(query, values)

    def search_database(self, table_name, name):
        """
        Search the specified table in the database for rows with a matching name.
        :param table_name: str, the name of the table to search.
        :param name: str, the name to search for.
        :return: list, a list of tuples representing the rows with matching name, if any;
                    otherwise, returns None.
        >>> db.search_database('user', 'John')
        [(1, 'John', 25)]
        """
        with self._connection() as conn:
            cursor = conn.cursor()
            col_name = self._get_key1_column_name(cursor, table_name)
            
            if col_name is None:
                return None
                
            query = f"SELECT * FROM {table_name} WHERE {col_name} = ?"
            cursor.execute(query, (name,))
            results = cursor.fetchall()
            
            return results if results else None

    def delete_from_database(self, table_name, name):
        """
        Delete rows from the specified table in the database with a matching name.
        :param table_name: str, the name of the table to delete rows from.
        :param name: str, the name to match for deletion.
        >>> db.delete_from_database('user', 'John')
        """
        with self._connection() as conn:
            cursor = conn.cursor()
            col_name = self._get_key1_column_name(cursor, table_name)
            
            if col_name:
                with conn:
                    query = f"DELETE FROM {table_name} WHERE {col_name} = ?"
                    conn.execute(query, (name,))
