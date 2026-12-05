<thought>*   Goal: Implement a `SQLGenerator` class.
    *   Methods to implement: `__init__`, `select`, `insert`, `update`, `delete`, `select_female_under_age`, `select_by_age_range`.
    *   Constraints: Follow PEP 8, maintainable code, no deep nesting, no unused variables, clear names, keep signatures unchanged.
    *   Specific requirements for each method based on docstrings and examples.

    *   `__init__(self, table_name)`: Store `table_name`.
    *   `select(self, fields=None, condition=None)`:
        *   `fields`: list or None. If None, use `*`.
        *   `condition`: str or None. If provided, add `WHERE condition`.
        *   Example: `select(['field1', 'field2'], 'filed3 = value1')` -> `'SELECT field1, field2 FROM table1 WHERE filed3 = value1;'`
    *   `insert(self, data)`:
        *   `data`: dict.
        *   Keys are columns, values are values.
        *   Values need to be handled (strings usually need quotes). Looking at the example: `{'key1': 'value1', 'key2': 'value2'}` -> `VALUES ('value1', 'value2')`.
        *   Wait, the example shows `'value1'` in quotes. I should probably handle quoting for strings.
    *   `update(self, data, condition)`:
        *   `data`: dict.
        *   `condition`: str.
        *   Example: `update({'field1': 'new_value1', 'field2': 'new_value2'}, "field3 = value1")` -> `"UPDATE table1 SET field1 = 'new_value1', field2 = 'new_value2' WHERE field3 = value1;"`
    *   `delete(self, condition)`:
        *   `condition`: str.
        *   Example: `delete("field1 = value1")` -> `'DELETE FROM table1 WHERE field1 = value1;'`
    *   `select_female_under_age(self, age)`:
        *   `age`: int.
        *   Example: `select_female_under_age(30)` -> `"SELECT * FROM table1 WHERE age < 30 AND gender = 'female';"`
    *   `select_by_age_range(self, min_age, max_age)`:
        *   `min_age`, `max_age`: int.
        *   Example: `select_by_age_range(20, 30)` -> `'SELECT * FROM table1 WHERE age BETWEEN 20 AND 30;'`

    *   *Quoting values*: In `insert` and `update`, the examples show string values wrapped in single quotes. I need a helper method to format values (strings get quotes, numbers don't).
    *   *Field joining*: `', '.join(fields)` for SELECT and INSERT.
    *   *Set clause*: `', '.join([f"{k} = {self._format_value(v)}" for k, v in data.items()])` for UPDATE.

    *   `_format_value(self, value)`:
        If `isinstance(value, str)`, return `f"'{value}'"`.
        Else, return `str(value)`.

    *   `select`:
        `cols = ", ".join(fields) if fields else "*"`
        `sql = f"SELECT {cols} FROM {self.table_name}"`
        `if condition: sql += f" WHERE {condition}"`
        `return sql + ";"`

    *   `insert`:
        `cols = ", ".join(data.keys())`
        `vals = ", ".join(self._format_value(v) for v in data.values())`
        `return f"INSERT INTO {self.table_name} ({cols}) VALUES ({vals});"`

    *   `update`:
        `sets = ", ".join(f"{k} = {self._format_value(v)}" for k, v in data.items())`
        `return f"UPDATE {self.table_name} SET {sets} WHERE {condition};"`

    *   `delete`:
        `return f"DELETE FROM {self.table_name} WHERE {condition};"`

    *   `select_female_under_age`:
        `return f"SELECT * FROM {self.table_name} WHERE age < {age} AND gender = 'female';"`

    *   `select_by_age_range`:
        `return f"SELECT * FROM {self.table_name} WHERE age BETWEEN {min_age} AND {max_age};"`

    *   PEP 8? Yes.
    *   Short methods? Yes.
    *   No duplicated code? Used `_format_value`.
    *   No deep nesting? Yes.
    *   Clear names? Yes.
    *   Signatures unchanged? Yes.

    *   `select(['field1', 'field2'], 'filed3 = value1')` -> `SELECT field1, field2 FROM table1 WHERE filed3 = value1;` (Matches)
    *   `insert({'key1': 'value1', 'key2': 'value2'})` -> `INSERT INTO table1 (key1, key2) VALUES ('value1', 'value2');` (Matches)
    *   `update({'field1': 'new_value1', 'field2': 'new_value2'}, "field3 = value1")` -> `UPDATE table1 SET field1 = 'new_value1', field2 = 'new_value2' WHERE field3 = value1;` (Matches)
    *   `delete("field1 = value1")` -> `DELETE FROM table1 WHERE field1 = value1;` (Matches)
    *   `select_female_under_age(30)` -> `SELECT * FROM table1 WHERE age < 30 AND gender = 'female';` (Matches)
    *   `select_by_age_range(20, 30)` -> `SELECT * FROM table1 WHERE age BETWEEN 20 AND 30;` (Matches)

    *Self-Correction on `_format_value`*: The prompt doesn't explicitly ask for a helper, but it's the cleanest way to handle the quoting logic seen in the examples.

    *Wait, looking at the `select` example*: `sql.select(['field1', 'field2'], 'filed3 = value1')` -> `'SELECT field1, field2 FROM table1 WHERE filed3 = value1;'`. Note that `filed3 = value1` is passed as a string and used as is. The `insert` and `update` methods take a dictionary, so the values in the dictionary need formatting.

    *Wait, looking at `update` example*: `sql.update({'field1': 'new_value1', 'field2': 'new_value2'}, "field3 = value1")` -> `"UPDATE table1 SET field1 = 'new_value1', field2 = 'new_value2' WHERE field3 = value1;"`.
    Here, the `data` values are quoted, but the `condition` string is used as-is. This confirms my `_format_value` logic for dictionary values and direct string usage for conditions.</thought>```python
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
        Helper method to format values for SQL statements.
        Wraps strings in single quotes.
        """
        if isinstance(value, str):
            return f"'{value}'"
        return str(value)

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