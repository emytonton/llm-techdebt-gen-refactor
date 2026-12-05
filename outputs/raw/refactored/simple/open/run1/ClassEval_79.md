<thought>*   Class: `SQLGenerator`
    *   Purpose: Generate SQL strings (SELECT, INSERT, UPDATE, DELETE).
    *   Methods:
        *   `__init__(table_name)`
        *   `select(fields=None, condition=None)`
        *   `insert(data)`
        *   `update(data, condition)`
        *   `delete(condition)`
        *   `select_female_under_age(age)`
        *   `select_by_age_range(min_age, max_age)`

    *   *Duplication in Value Formatting:* Both `insert` and `update` manually check `isinstance(v, str)` to wrap values in single quotes. This logic should be centralized.
    *   *Duplication in SELECT logic:* `select_female_under_age` and `select_by_age_range` are essentially wrappers around the `select` method but they don't use it. They rewrite the `SELECT * FROM ... WHERE ...` logic.
    *   *String Concatenation:* `select` uses `+=` for the condition, which is fine but can be cleaner.
    *   *Hardcoded Logic:* The specific query methods (`select_female_under_age`, `select_by_age_range`) are very specific. While the prompt says not to change public method signatures, they should internally leverage the generic `select` method to reduce duplication.

    *   Create a private helper method `_format_value(value)` to handle the quoting of strings.
    *   Refactor `select_female_under_age` and `select_by_age_range` to call `self.select()`.
    *   Clean up the `select` method for better readability.

    *   `_format_value(val)`:
        ```python
        def _format_value(self, value):
            return f"'{value}'" if isinstance(value, str) else str(value)
        ```

    *   `insert(data)`:
        ```python
        columns = ", ".join(data.keys())
        values = ", ".join(self._format_value(v) for v in data.values())
        return f"INSERT INTO {self.table_name} ({columns}) VALUES ({values});"
        ```

    *   `update(data, condition)`:
        ```python
        set_clause = ", ".join(f"{k} = {self._format_value(v)}" for k, v in data.items())
        return f"UPDATE {self.table_name} SET {set_clause} WHERE {condition};"
        ```

    *   `select_female_under_age(age)`:
        ```python
        return self.select(condition=f"age < {age} AND gender = 'female'")
        ```

    *   `select_by_age_range(min_age, max_age)`:
        ```python
        return self.select(condition=f"age BETWEEN {min_age} AND {max_age}")
        ```

    *   `select(fields=None, condition=None)`:
        ```python
        fields_str = ", ".join(fields) if fields else "*"
        sql = f"SELECT {fields_str} FROM {self.table_name}"
        if condition:
            sql += f" WHERE {condition}"
        return f"{sql};"
        ```

    *   Class name: `SQLGenerator` (Same)
    *   `__init__(self, table_name)` (Same)
    *   `select(self, fields=None, condition=None)` (Same)
    *   `insert(self, data)` (Same)
    *   `update(self, data, condition)` (Same)
    *   `delete(self, condition)` (Same)
    *   `select_female_under_age(self, age)` (Same)
    *   `select_by_age_range(self, min_age, max_age)` (Same)

    *   `select_female_under_age(30)` -> `SELECT * FROM table1 WHERE age < 30 AND gender = 'female';` (Matches)
    *   `select_by_age_range(20, 30)` -> `SELECT * FROM table1 WHERE age BETWEEN 20 AND 30;` (Matches)
    *   `insert({'k': 'v'})` -> `INSERT INTO table1 (k) VALUES ('v');` (Matches)
    *   `update({'k': 'v'}, 'c=1')` -> `UPDATE table1 SET k = 'v' WHERE c=1;` (Matches)

    *   Remove code smells? Yes (duplicated formatting, duplicated SELECT logic).
    *   Reduce complexity? Yes.
    *   Improve readability? Yes.
    *   External behavior unchanged? Yes.</thought>```python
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

    def _format_value(self, value):
        """
        Helper method to format values for SQL statements, adding quotes to strings.
        :param value: Any
        :return: str
        """
        return f"'{value}'" if isinstance(value, str) else str(value)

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
        return f"{sql};"

    def insert(self, data):
        """
        Generates an INSERT SQL statement based on the given data.
        :param data: dict. The data to be inserted, in dictionary form where keys are field names and values are field values.
        :return: str. The generated SQL statement.
        >>> sql.insert({'key1': 'value1', 'key2': 'value2'})
        "INSERT INTO table1 (key1, key2) VALUES ('value1', 'value2');"
        """
        columns = ", ".join(data.keys())
        values = ", ".join(self._format_value(v) for v in data.values())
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
        set_clause = ", ".join(f"{k} = {self._format_value(v)}" for k, v in data.items())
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
        condition = f"age < {age} AND gender = 'female'"
        return self.select(condition=condition)

    def select_by_age_range(self, min_age, max_age):
        """
        Generates a SQL statement to select records within a specified age range.
        :param min_age: int. The minimum age.
        :param max_age: int. The maximum age.
        :return: str. The generated SQL statement.
        >>> sql.select_by_age_range(20, 30)
        'SELECT * FROM table1 WHERE age BETWEEN 20 AND 30;'
        """
        condition = f"age BETWEEN {min_age} AND {max_age}"
        return self.select(condition=condition)
```