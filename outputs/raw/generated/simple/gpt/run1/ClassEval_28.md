```python
import sqlite3
import pandas as pd

class DatabaseProcessor:
    """
    This is a class for processing a database, supporting to create tables, insert data into the database, search for data based on name, and delete data from the database.
    """

    def __init__(self, database_name):
        """
        Initialize database name of database processor
        """
        self.database_name = database_name
        self.table_schemas = {}  # Stores table_name -> (key1, key2)

    def create_table(self, table_name, key1, key2):
        """
        Create a new table in the database if it doesn't exist.
        And make id (INTEGER) as PRIMARY KEY, make key1 as TEXT, key2 as INTEGER
        :param table_name: str, the name of the table to create.
        :param key1: str, the name of the first column in the table.
        :param key2: str, the name of the second column in the table.
        >>> db.create_table('user', 'name', 'age')
        """
        conn = sqlite3.connect(self.database_name)
        cursor = conn.cursor()
        cursor.execute(f"""
            CREATE TABLE IF NOT EXISTS {table_name} (
                id INTEGER PRIMARY KEY,
                {key1} TEXT,
                {key2} INTEGER
            )
        """)
        conn.commit()
        conn.close()
        # Remember the schema for later search/delete operations
        self.table_schemas[table_name] = (key1, key2)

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
        conn = sqlite3.connect(self.database_name)
        cursor = conn.cursor()
        # Column names are taken from the keys of the first dictionary
        columns = list(data[0].keys())
        placeholders = ', '.join(['?'] * len(columns))
        columns_str = ', '.join(columns)
        sql = f"INSERT INTO {table_name} ({columns_str}) VALUES ({placeholders})"
        for row in data:
            values = [row[col] for col in columns]
            cursor.execute(sql, values)
        conn.commit()
        conn.close()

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
        # Retrieve the column name that holds the "name" (key1) from stored schema
        if table_name not in self.table_schemas:
            return None
        key1 = self.table_schemas[table_name][0]
        conn = sqlite3.connect(self.database_name)
        cursor = conn.cursor()
        cursor.execute(f"SELECT * FROM {table_name} WHERE {key1} = ?", (name,))
        rows = cursor.fetchall()
        conn.close()
        return rows if rows else None

    def delete_from_database(self, table_name, name):
        """
        Delete rows from the specified table in the database with a matching name.
        :param table_name: str, the name of the table to delete rows from.
        :param name: str, the name to match for deletion.
        >>> db.delete_from_database('user', 'John')
        """
        if table_name not in self.table_schemas:
            return
        key1 = self.table_schemas[table_name][0]
        conn = sqlite3.connect(self.database_name)
        cursor = conn.cursor()
        cursor.execute(f"DELETE FROM {table_name} WHERE {key1} = ?", (name,))
        conn.commit()
        conn.close()
```