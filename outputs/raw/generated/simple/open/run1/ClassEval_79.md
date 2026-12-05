<thought>*   Class Name: `SQLGenerator`
    *   Purpose: Generate SQL statements (SELECT, INSERT, UPDATE, DELETE).
    *   Methods to implement:
        *   `__init__(self, table_name)`
        *   `select(self, fields=None, condition=None)`
        *   `insert(self, data)`
        *   `update(self, data, condition)`
        *   `delete(self, condition)`
        *   `select_female_under_age(self, age)`
        *   `select_by_age_range(self, min_age, max_age)`

    *   `__init__(self, table_name)`:
        *   Store `table_name`.

    *   `select(self, fields=None, condition=None)`:
        *   `fields`: If `None`, use `*`. If a list, join with `, `.
        *   `condition`: If provided, add ` WHERE {condition}`.
        *   End with `;`.
        *   Example: `sql.select(['field1', 'field2'], 'filed3 = value1')` -> `'SELECT field1, field2 FROM table1 WHERE filed3 = value1;'`

    *   `insert(self, data)`:
        *   `data`: Dictionary `{field: value}`.
        *   Columns: Join keys with `, `.
        *   Values: Join values with `, `. Values should be wrapped in single quotes if they are strings (based on the docstring example: `'value1'`, `'value2'`).
        *   Example: `sql.insert({'key1': 'value1', 'key2': 'value2'})` -> `"INSERT INTO table1 (key1, key2) VALUES ('value1', 'value2');"`

    *   `update(self, data, condition)`:
        *   `data`: Dictionary `{field: value}`.
        *   Set clause: Join `field = 'value'` with `, `.
        *   Condition: ` WHERE {condition}`.
        *   Example: `sql.update({'field1': 'new_value1', 'field2': 'new_value2'}, "field3 = value1")` -> `"UPDATE table1 SET field1 = 'new_value1', field2 = 'new_value2' WHERE field3 = value1;"`

    *   `delete(self, condition)`:
        *   `condition`: ` WHERE {condition}`.
        *   Example: `sql.delete("field1 = value1")` -> `'DELETE FROM table1 WHERE field1 = value1;'`

    *   `select_female_under_age(self, age)`:
        *   Hardcoded logic: `SELECT * FROM {table_name} WHERE age < {age} AND gender = 'female';`
        *   Example: `sql.select_female_under_age(30)` -> `"SELECT * FROM table1 WHERE age < 30 AND gender = 'female';"`

    *   `select_by_age_range(self, min_age, max_age)`:
        *   Hardcoded logic: `SELECT * FROM {table_name} WHERE age BETWEEN {min_age} AND {max_age};`
        *   Example: `sql.select_by_age_range(20, 30)` -> `'SELECT * FROM table1 WHERE age BETWEEN 20 AND 30;'`

    *   *Handling values in `insert` and `update`*: The docstrings show values wrapped in single quotes (e.g., `'value1'`). I should check if the value is a string and wrap it, or just wrap everything for simplicity as per the examples. Looking at the examples:
        *   `insert({'key1': 'value1', 'key2': 'value2'})` -> `VALUES ('value1', 'value2')`
        *   `update({'field1': 'new_value1', 'field2': 'new_value2'}, ...)` -> `SET field1 = 'new_value1', field2 = 'new_value2'`
        *   It seems the implementation should handle the quoting of values.

    *   *Refining `select`*:
        ```python
        fields_str = ", ".join(fields) if fields else "*"
        sql = f"SELECT {fields_str} FROM {self.table_name}"
        if condition:
            sql += f" WHERE {condition}"
        return sql + ";"
        ```

    *   *Refining `insert`*:
        ```python
        cols = ", ".join(data.keys())
        vals = ", ".join([f"'{v}'" if isinstance(v, str) else str(v) for v in data.values()])
        return f"INSERT INTO {self.table_name} ({cols}) VALUES ({vals});"
        ```

    *   *Refining `update`*:
        ```python
        set_clause = ", ".join([f"{k} = '{v}'" if isinstance(v, str) else f"{k} = {v}" for k, v in data.items()])
        return f"UPDATE {self.table_name} SET {set_clause} WHERE {condition};"
        ```

    *   *Refining `delete`*:
        ```python
        return f"DELETE FROM {self.table_name} WHERE {condition};"
        ```

    *   *Refining `select_female_under_age`*:
        ```python
        return f"SELECT * FROM {self.table_name} WHERE age < {age} AND gender = 'female';"
        ```

    *   *Refining `select_by_age_range`*:
        ```python
        return f"SELECT * FROM {self.table_name} WHERE age BETWEEN {min_age} AND {max_age};"
        ```

    *   `select(['field1', 'field2'], 'filed3 = value1')` -> `SELECT field1, field2 FROM table1 WHERE filed3 = value1;` (Matches)
    *   `insert({'key1': 'value1', 'key2': 'value2'})` -> `INSERT INTO table1 (key1, key2) VALUES ('value1', 'value2');` (Matches)
    *   `update({'field1': 'new_value1', 'field2': 'new_value2'}, "field3 = value1")` -> `UPDATE table1 SET field1 = 'new_value1', field2 = 'new_value2' WHERE field3 = value1;` (Matches)
    *   `delete("field1 = value1")` -> `DELETE FROM table1 WHERE field1 = value1;` (Matches)
    *   `select_female_under_age(30)` -> `SELECT * FROM table1 WHERE age < 30 AND gender = 'female';` (Matches)
    *   `select_by_age_range(20, 30)` -> `SELECT * FROM table1 WHERE age BETWEEN 20 AND 30;` (Matches)

    *   Ensure all method signatures are identical to the prompt.
    *   Ensure docstrings are preserved.
    *   Ensure the class name is `SQLGenerator`.</thought>```python
class SQLGenerator:
    """
    This class generates SQL statements for common operations on a table, such as SELECT, INSERT, UPDATE, and DELETE.
    """

    def __init__(self, table_name):
        """
        Initialize the table name.
        :param table_name: str
        """
        self.table_name = table_name

    def select(self, fields=None, condition=None):
        """
        Generates a SELECT SQL statement based on the specified fields and conditions.
        :param fields: list, optional. Default is None. The list of fields to be queried.
        :param condition: str, optional. Default is None. The condition expression for the query.
        :return: str. The generated SQL statement.
        >>> sql = SQLGenerator('table1')
        >>> sql.select(['field1', 'field2'], 'filed3 = value1')
        'SELECT field1, field2 FROM table1 WHERE filed3 = value1;'
        """
        fields_str = ", ".join(fields) if fields else "*"
        sql = f"SELECT {fields_str} FROM {self.table_name}"
        if condition:
            sql += f" WHERE {condition}"
        return sql + ";"

    def insert(self, data):
        """
        Generates an INSERT SQL statement based on the given data.
        :param data: dict. The data to be inserted, in dictionary form where keys are field names and values are field values.
        :return: str. The generated SQL statement.
        >>> sql.insert({'key1': 'value1', 'key2': 'value2'})
        "INSERT INTO table1 (key1, key2) VALUES ('value1', 'value2');"
        """
        columns = ", ".join(data.keys())
        values = ", ".join([f"'{v}'" if isinstance(v, str) else str(v) for v in data.values()])
        return f"INSERT INTO {self.table_name} ({columns}) VALUES ({values});"

    def update(self, data, condition):
        """
        Generates an UPDATE SQL statement based on the given data and condition.
        :param data: dict. The data to be updated, in dictionary form where keys are field names and values are new field values.
        :param condition: str. The condition expression for the update.
        :return: str. The generated SQL statement.
        >>> sql.update({'field1': 'new_value1', 'field2': 'new_value2'}, "field3 = value1")
        "UPDATE table1 SET field1 = 'new_value1', field2 = 'new_value2' WHERE field3 = value1;"
        """
        set_clause = ", ".join([f"{k} = '{v}'" if isinstance(v, str) else f"{k} = {v}" for k, v in data.items()])
        return f"UPDATE {self.table_name} SET {set_clause} WHERE {condition};"

    def delete(self, condition):
        """
        Generates a DELETE SQL statement based on the given condition.
        :param condition: str. The condition expression for the delete.
        :return: str. The generated SQL statement.
        >>> sql.delete("field1 = value1")
        'DELETE FROM table1 WHERE field1 = value1;'
        """
        return f"DELETE FROM {self.table_name} WHERE {condition};"

    def select_female_under_age(self, age):
        """
        Generates a SQL statement to select females under a specified age.
        :param age: int. The specified age.
        :return: str. The generated SQL statement.
        >>> sql.select_female_under_age(30)
        "SELECT * FROM table1 WHERE age < 30 AND gender = 'female';"
        """
        return f"SELECT * FROM {self.table_name} WHERE age < {age} AND gender = 'female';"

    def select_by_age_range(self, min_age, max_age):
        """
        Generates a SQL statement to select records within a specified age range.
        :param min_age: int. The minimum age.
        :param max_age: int. The maximum age.
        :return: str. The generated SQL statement.
        >>> sql.select_by_age_range(20, 30)
        'SELECT * FROM table1 WHERE age BETWEEN 20 AND 30;'
        """
        return f"SELECT * FROM {self.table_name} WHERE age BETWEEN {min_age} AND {max_age};"
```