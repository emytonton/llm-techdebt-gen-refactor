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
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                {key1} TEXT,
                {key2} INTEGER
            )
        """)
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
        
        # Determine the keys from the first dictionary to form the columns
        keys = list(data[0].keys())
        columns = ", ".join(keys)
        placeholders = ", ".join(["?" for _ in keys])
        
        query = f"INSERT INTO {table_name} ({columns}) VALUES ({placeholders})"
        
        rows = [[row[key] for key in keys] for row in data]
        cursor.executemany(query, rows)
        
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
        
        # Assuming the first column after 'id' is the name column, or we can query using LIKE or equality.
        # Typically key1 is the name column. Let's inspect the columns or use PRAGMA table_info to be robust,
        # or simply search across TEXT columns where value equals `name`.
        # A standard approach assuming the standard schema where the second column (first after id) is the name:
        cursor.execute(f"PRAGMA table_info({table_name})")
        columns = cursor.fetchall()
        # columns format: (cid, name, type, notnull, dflt_value, pk)
        text_columns = [col[1] for col in columns if col[2].upper() == 'TEXT']
        
        if not text_columns:
            conn.close()
            return None
            
        # Build a WHERE clause checking text columns for the name
        where_clauses = [f"{col} = ?" for col in text_columns]
        query = f"SELECT * FROM {table_name} WHERE " + " OR ".join(where_clauses)
        
        cursor.execute(query, tuple(name for _ in text_columns))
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
        conn = sqlite3.connect(self.database_name)
        cursor = conn.cursor()
        
        cursor.execute(f"PRAGMA table_info({table_name})")
        columns = cursor.fetchall()
        text_columns = [col[1] for col in columns if col[2].upper() == 'TEXT']
        
        if text_columns:
            where_clauses = [f"{col} = ?" for col in text_columns]
            query = f"DELETE FROM {table_name} WHERE " + " OR ".join(where_clauses)
            cursor.execute(query, tuple(name for _ in text_columns))
            conn.commit()
            
        conn.close()
```