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
        # Use f-string for table and column names as they cannot be parameterized in SQL
        query = f"CREATE TABLE IF NOT EXISTS {table_name} (id INTEGER PRIMARY KEY, {key1} TEXT, {key2} INTEGER)"
        cursor.execute(query)
        conn.commit()
        conn.close()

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
        
        # Extract column names from the first dictionary
        columns = data[0].keys()
        cols_str = ", ".join(columns)
        placeholders = ", ".join(["?"] * len(columns))
        
        # Extract values from all dictionaries
        values = [tuple(row.values()) for row in data]
        
        query = f"INSERT INTO {table_name} ({cols_str}) VALUES ({placeholders})"
        cursor.executemany(query, values)
        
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
        conn = sqlite3.connect(self.database_name)
        cursor = conn.cursor()
        
        # To find the column name corresponding to 'key1', we query the table info.
        # PRAGMA table_info returns (cid, name, type, notnull, dflt_value, pk)
        cursor.execute(f"PRAGMA table_info({table_name})")
        columns_info = cursor.fetchall()
        
        if len(columns_info) < 2:
            conn.close()
            return None
            
        # The second column (index 1) is the one created as key1
        key1_column_name = columns_info[1][1]
        
        query = f"SELECT * FROM {table_name} WHERE {key1_column_name} = ?"
        cursor.execute(query, (name,))
        results = cursor.fetchall()
        
        conn.close()
        return results if results else None

    def delete_from_database(self, table_name, name):
        """
        Delete rows from the specified table in the database with a matching name.
        :param table_name: str, the name of the table to delete rows from.
        :param name: str, the name to match for deletion.
        >>> db.delete_from_database('user', 'John')
        """
        conn = sqlite3.connect(self.database_name)
        cursor = conn.cursor()
        
        # Identify the key1 column name dynamically
        cursor.execute(f"PRAGMA table_info({table_name})")
        columns_info = cursor.fetchall()
        
        if len(columns_info) >= 2:
            key1_column_name = columns_info[1][1]
            query = f"DELETE FROM {table_name} WHERE {key1_column_name} = ?"
            cursor.execute(query, (name,))
            conn.commit()
            
        conn.close()
