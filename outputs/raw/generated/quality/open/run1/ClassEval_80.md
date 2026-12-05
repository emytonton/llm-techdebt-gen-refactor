<thought>*   Goal: Implement a `SQLQueryBuilder` class with four static methods: `select`, `insert`, `delete`, and `update`.
    *   Requirements:
        *   Follow PEP 8.
        *   Maintainable code (short methods, no duplication, clear names).
        *   Keep class/method names and signatures unchanged.
        *   Handle specific input types: `table` (str), `columns` (list or str), `where` (dict), `data` (dict).
        *   Output format: SQL strings.
        *   Specific formatting for values: The examples show values wrapped in single quotes (e.g., `'15'`, `'Test'`), regardless of whether they are integers or strings.

    *   `select(table, columns='*', where=None)`:
        *   `columns` can be a list or a string. If it's a list, join with `, `.
        *   `where` is a dict. Convert to `WHERE key1='val1' AND key2='val2'`.
    *   `insert(table, data)`:
        *   `data` is a dict. Keys go in `(...)`, values go in `VALUES (...)`.
    *   `delete(table, where=None)`:
        *   `where` is a dict. Convert to `WHERE key1='val1' AND key2='val2'`.
    *   `update(table, data, where=None)`:
        *   `data` is a dict. Convert to `SET key1='val1', key2='val2'`.
        *   `where` is a dict. Convert to `WHERE key1='val1' AND key2='val2'`.

    *   Since `where` logic is repeated in `select`, `delete`, and `update`, I should create a helper method to handle the `WHERE` clause generation.
    *   Since value formatting (wrapping in single quotes) is repeated, I should create a helper method for that.

    *   *Helper 1: `_format_value(val)`*
        Returns `f"'{val}'"`.

    *   *Helper 2: `_build_where_clause(where)`*
        If `where` is None or empty, return empty string.
        Otherwise, join `f"{k}={_format_value(v)}"` with `" AND "`.
        Prepend `" WHERE "`.

    *   *Helper 3: `_build_set_clause(data)`*
        Join `f"{k}={_format_value(v)}"` with `", "`.
        Prepend `" SET "`.

    *   `select`:
        *   `cols = ", ".join(columns) if isinstance(columns, list) else columns`
        *   `where_clause = _build_where_clause(where)`
        *   `return f"SELECT {cols} FROM {table}{where_clause}"`

    *   `insert`:
        *   `keys = ", ".join(data.keys())`
        *   `vals = ", ".join(_format_value(v) for v in data.values())`
        *   `return f"INSERT INTO {table} ({keys}) VALUES ({vals})"`

    *   `delete`:
        *   `where_clause = _build_where_clause(where)`
        *   `return f"DELETE FROM {table}{where_clause}"`

    *   `update`:
        *   `set_clause = _build_set_clause(data)`
        *   `where_clause = _build_where_clause(where)`
        *   `return f"UPDATE {table}{set_clause}{where_clause}"`

    *   The prompt asks for static methods. The helpers can also be static methods or private methods. Since the class is designed as a utility, static methods are appropriate.
    *   Wait, the prompt says "keep the class name, method names and signatures unchanged". I can add private helper methods as long as I don't change the public API.

    *   `select('table1', columns=["col1","col2"], where={"age": 15})` -> `"SELECT col1, col2 FROM table1 WHERE age='15'"`
    *   `insert('table1', {'name': 'Test', 'age': 14})` -> `"INSERT INTO table1 (name, age) VALUES ('Test', '14')"`
    *   `delete('table1', {'name': 'Test', 'age': 14})` -> `"DELETE FROM table1 WHERE name='Test' AND age='14'"`
    *   `update('table1', {'name': 'Test2', 'age': 15}, where={'name':'Test'})` -> `"UPDATE table1 SET name='Test2', age='15' WHERE name='Test'"`

    *   PEP 8: Yes.
    *   Short methods: Yes.
    *   No duplication: Yes (using helpers).
    *   Clear names: Yes.
    *   Signatures unchanged: Yes.

    *Self-Correction on `_build_where_clause`:*
    If `where` is `None`, it should return an empty string.
    If `where` is `{}`, it should return an empty string.

    *Self-Correction on `columns` in `select`:*
    The docstring says `columns: list of str, ['col1', 'col2']`, but the default is `'*'`. I must handle both.

    *Refining the helper methods:*
    Since the class is meant to be a utility, I'll make the helpers `_private` static methods.

    ```python
    class SQLQueryBuilder:
        @staticmethod
        def _format_value(value):
            return f"'{value}'"

        @staticmethod
        def _build_where(where):
            if not where:
                return ""
            conditions = [f"{k}={SQLQueryBuilder._format_value(v)}" for k, v in where.items()]
            return " WHERE " + " AND ".join(conditions)

        # ... other methods ...
    ```

    Wait, looking at the `update` example: `"UPDATE table1 SET name='Test2', age='15' WHERE name='Test'"`
    The `SET` part is comma-separated, the `WHERE` part is `AND` separated.

    Let's double check the `select` example: `"SELECT col1, col2 FROM table1 WHERE age='15'"`
    The `columns` are comma-separated.

    Everything seems consistent.

    *   `select`: `columns` can be `*` (str) or `['col1', 'col2']` (list).
    *   `insert`: `data` is dict.
    *   `delete`: `where` is dict.
    *   `update`: `data` is dict, `where` is dict.

    One detail: The docstring for `select` says `columns: list of str`, but the default is `'*'`. I will handle both.

    Final check on the `update` method:
    `update('table1', {'name': 'Test2', 'age': 15}, where = {'name':'Test'})`
    `SET name='Test2', age='15'`
    `WHERE name='Test'`
    Result: `"UPDATE table1 SET name='Test2', age='15' WHERE name='Test'"`

    Final check on `insert`:
    `insert('table1', {'name': 'Test', 'age': 14})`
    `INSERT INTO table1 (name, age) VALUES ('Test', '14')`

    Final check on `delete`:
    `delete('table1', {'name': 'Test', 'age': 14})`
    `DELETE FROM table1 WHERE name='Test' AND age='14'`

    All match.</thought>```python
class SQLQueryBuilder:
    """
    This class provides to build SQL queries, including SELECT, INSERT, UPDATE, and DELETE statements.
    """

    @staticmethod
    def _format_value(value):
        """Helper to wrap values in single quotes as per requirements."""
        return f"'{value}'"

    @staticmethod
    def _build_where_clause(where):
        """Helper to build the WHERE part of a SQL statement."""
        if not where:
            return ""
        conditions = [
            f"{key}={SQLQueryBuilder._format_value(value)}"
            for key, value in where.items()
        ]
        return " WHERE " + " AND ".join(conditions)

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
        cols_str = ", ".join(columns) if isinstance(columns, list) else columns
        where_clause = SQLQueryBuilder._build_where_clause(where)
        return f"SELECT {cols_str} FROM {table}{where_clause}"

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
        values = ", ".join(SQLQueryBuilder._format_value(v) for v in data.values())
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
        where_clause = SQLQueryBuilder._build_where_clause(where)
        return f"DELETE FROM {table}{where_clause}"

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
        set_parts = [
            f"{key}={SQLQueryBuilder._format_value(value)}"
            for key, value in data.items()
        ]
        set_clause = " SET " + ", ".join(set_parts)
        where_clause = SQLQueryBuilder._build_where_clause(where)
        return f"UPDATE {table}{set_clause}{where_clause}"
```