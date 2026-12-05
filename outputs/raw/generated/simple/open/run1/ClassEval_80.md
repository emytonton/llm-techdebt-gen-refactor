<thought>*   Goal: Implement a *   Goal: Implement a `SQLQueryBuilder` class with four static methods: `select`, `insert`, `delete`, and `update`.
    *   Constraints: Keep class name, method names, and signatures unchanged. Follow docstrings exactly.
    *   Specifics for each method:
        *   `select(table, columns='*', where=None)`:
            *   `columns` can be a string (default '*') or a list of strings.
            *   `where` is a dict.
            *   Example: `SQLQueryBuilder.select('table1', columns = ["col1","col2"], where = {"age": 15})` -> `"SELECT col1, col2 FROM table1 WHERE age='15'"`
            *   Note: The example shows values wrapped in single quotes, even for integers.
        *   `insert(table, data)`:
            *   `data` is a dict.
            *   Example: `SQLQueryBuilder.insert('table1', {'name': 'Test', 'age': 14})` -> `"INSERT INTO table1 (name, age) VALUES ('Test', '14')"`
            *   Note: Values wrapped in single quotes.
        *   `delete(table, where=None)`:
            *   `where` is a dict.
            *   Example: `SQLQueryBuilder.delete('table1', {'name': 'Test', 'age': 14})` -> `"DELETE FROM table1 WHERE name='Test' AND age='14'"`
            *   Note: Values wrapped in single quotes, conditions joined by `AND`.
        *   `update(table, data, where=None)`:
            *   `data` is a dict.
            *   `where` is a dict.
            *   Example: `SQLQueryBuilder.update('table1', {'name': 'Test2', 'age': 15}, where = {'name':'Test'})` -> `"UPDATE table1 SET name='Test2', age='15' WHERE name='Test'"`
            *   Note: Values wrapped in single quotes.

    *   The examples consistently show values wrapped in single quotes (e.g., `age='15'`, `age='14'`).
    *   I need a helper or a consistent way to format these values. Since the prompt asks for the class implementation, I'll handle the string formatting inside each method.

    *   `select`:
        *   Handle `columns`: if list, join with `, `. If string, use as is.
        *   Handle `where`: if provided, iterate through keys/values, format as `key='value'`, join with ` AND `.
        *   Combine: `SELECT {cols} FROM {table} WHERE {where_clause}`.

    *   `insert`:
        *   Keys from `data` joined by `, `.
        *   Values from `data` formatted as `'value'` and joined by `, `.
        *   Combine: `INSERT INTO {table} ({cols}) VALUES ({vals})`.

    *   `delete`:
        *   Handle `where`: iterate through keys/values, format as `key='value'`, join with ` AND `.
        *   Combine: `DELETE FROM {table} WHERE {where_clause}`.

    *   `update`:
        *   Handle `data`: iterate through keys/values, format as `key='value'`, join with `, `.
        *   Handle `where`: iterate through keys/values, format as `key='value'`, join with ` AND `.
        *   Combine: `UPDATE {table} SET {set_clause} WHERE {where_clause}`.

    *   *Select*: `columns` is `["col1", "col2"]` -> `"col1, col2"`. `where` is `{"age": 15}` -> `"age='15'"`. Result: `"SELECT col1, col2 FROM table1 WHERE age='15'"` (Matches example).
    *   *Insert*: `data` is `{'name': 'Test', 'age': 14}`. Keys: `"name, age"`. Values: `"'Test', '14'"`. Result: `"INSERT INTO table1 (name, age) VALUES ('Test', '14')"` (Matches example).
    *   *Delete*: `where` is `{'name': 'Test', 'age': 14}`. Result: `"DELETE FROM table1 WHERE name='Test' AND age='14'"` (Matches example).
    *   *Update*: `data` is `{'name': 'Test2', 'age': 15}`, `where` is `{'name':'Test'}`. Set: `"name='Test2', age='15'"`. Where: `"name='Test'"`. Result: `"UPDATE table1 SET name='Test2', age='15' WHERE name='Test'"` (Matches example).

    *   What if `where` is `None` in `select`, `delete`, or `update`?
        *   The docstrings don't explicitly say what to do, but usually, the `WHERE` clause is omitted.
        *   Example: `SQLQueryBuilder.select('table1')` -> `"SELECT * FROM table1"`.
    *   What if `columns` is a string?
        *   `SQLQueryBuilder.select('table1', columns='id')` -> `"SELECT id FROM table1"`.

    *   Ensure all methods are `@staticmethod`.
    *   Ensure signatures match exactly.
    *   Ensure return types are strings.</thought>```python
class SQLQueryBuilder:
    """
    This class provides to build SQL queries, including SELECT, INSERT, UPDATE, and DELETE statements. 
    """

    @staticmethod
    def select(table, columns='*', where=None):
        """
        Generate the SELECT SQL statement from the given parameters.
        :param table: str, the query table in database.
        :param columns: list of str, ['col1', 'col2'].
        :param where: dict, {key1: value1, key2: value2 ...}. The query condition.
        return query: str, the SQL query statement.
        >>> SQLQueryBuilder.select('table1', columns = ["col1","col2"], where = {"age": 15})
        "SELECT col1, col2 FROM table1 WHERE age='15'"
        """
        if isinstance(columns, list):
            cols_str = ", ".join(columns)
        else:
            cols_str = columns

        query = f"SELECT {cols_str} FROM {table}"
        
        if where:
            where_clause = " AND ".join([f"{k}='{v}'" for k, v in where.items()])
            query += f" WHERE {where_clause}"
            
        return query

    @staticmethod
    def insert(table, data):
        """
        Generate the INSERT SQL statement from the given parameters.
        :param table: str, the table to be inserted in database.
        :param data: dict, the key and value in SQL insert statement
        :return query: str, the SQL insert statement.
        >>> SQLQueryBuilder.insert('table1', {'name': 'Test', 'age': 14})
        "INSERT INTO table1 (name, age) VALUES ('Test', '14')"
        """
        columns = ", ".join(data.keys())
        values = ", ".join([f"'{v}'" for v in data.values()])
        return f"INSERT INTO {table} ({columns}) VALUES ({values})"

    @staticmethod
    def delete(table, where=None):
        """
        Generate the DELETE SQL statement from the given parameters.
        :param table: str, the table that will be excuted with DELETE operation in database
        :param where: dict, {key1: value1, key2: value2 ...}. The query condition.
        :return query: str, the SQL delete statement.
        >>> SQLQueryBuilder.delete('table1', {'name': 'Test', 'age': 14})
        "DELETE FROM table1 WHERE name='Test' AND age='14'"
        """
        query = f"DELETE FROM {table}"
        if where:
            where_clause = " AND ".join([f"{k}='{v}'" for k, v in where.items()])
            query += f" WHERE {where_clause}"
        return query

    @staticmethod
    def update(table, data, where=None):
        """
        Generate the UPDATE SQL statement from the given parameters.
        :param table: str, the table that will be excuted with UPDATE operation in database
        :param data: dict, the key and value in SQL update statement
        :param where: dict, {key1: value1, key2: value2 ...}. The query condition.
        >>> SQLQueryBuilder.update('table1', {'name': 'Test2', 'age': 15}, where = {'name':'Test'})
        "UPDATE table1 SET name='Test2', age='15' WHERE name='Test'"
        """
        set_clause = ", ".join([f"{k}='{v}'" for k, v in data.items()])
        query = f"UPDATE {table} SET {set_clause}"
        
        if where:
            where_clause = " AND ".join([f"{k}='{v}'" for k, v in where.items()])
            query += f" WHERE {where_clause}"
            
        return query
```