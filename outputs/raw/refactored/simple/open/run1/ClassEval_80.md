<thought>*   Class: `SQLQueryBuilder`
    *   Methods: `select`, `insert`, `delete`, `update` (all `@staticmethod`).
    *   Functionality: Generates SQL strings based on input parameters.
    *   Constraints: Keep class name, public method names, signatures, and return values exactly as they are.

    *   *Duplication:* The logic for generating the `WHERE` clause is repeated in `select`, `delete`, and `update`.
    *   *Duplication:* The logic for formatting key-value pairs as `key='value'` is repeated in `insert` (partially), `update`, and the `WHERE` clauses.
    *   *Complexity:* While the methods are simple, the repetition makes maintenance harder. If the quoting logic changes (e.g., handling numbers vs strings), it must be changed in four places.
    *   *Readability:* The string formatting is okay, but helper methods would make the intent clearer.

    *   Create a private helper method `_build_where_clause(where)` to handle the `WHERE` logic.
    *   Create a private helper method `_format_kv(k, v)` or similar to handle the `'value'` quoting.
    *   Ensure the `select` method handles the `columns` list/string logic cleanly.

    *   `_build_where_clause(where)`:
        ```python
        if not where:
            return ""
        clauses = [f"{k}='{v}'" for k, v in where.items()]
        return f" WHERE {' AND '.join(clauses)}"
        ```

    *   `_format_assignment(k, v)`:
        ```python
        return f"{k}='{v}'"
        ```

    *   `select(table, columns='*', where=None)`:
        ```python
        cols_str = ", ".join(columns) if isinstance(columns, list) else columns
        query = f"SELECT {cols_str} FROM {table}"
        return query + SQLQueryBuilder._build_where_clause(where)
        ```

    *   `insert(table, data)`:
        ```python
        columns = ", ".join(data.keys())
        values = ", ".join([f"'{v}'" for v in data.values()])
        return f"INSERT INTO {table} ({columns}) VALUES ({values})"
        ```

    *   `delete(table, where=None)`:
        ```python
        query = f"DELETE FROM {table}"
        return query + SQLQueryBuilder._build_where_clause(where)
        ```

    *   `update(table, data, where=None)`:
        ```python
        set_clause = ", ".join([f"{k}='{v}'" for k, v in data.items()])
        query = f"UPDATE {table} SET {set_clause}"
        return query + SQLQueryBuilder._build_where_clause(where)
        ```

    *   Class name: `SQLQueryBuilder` (Check)
    *   Method names: `select`, `insert`, `delete`, `update` (Check)
    *   Signatures:
        *   `select(table, columns='*', where=None)` (Check)
        *   `insert(table, data)` (Check)
        *   `delete(table, where=None)` (Check)
        *   `update(table, data, where=None)` (Check)
    *   Return values: Strings matching the original logic (Check).

    *   The original code uses `f"{k}='{v}'"`. I should stick to this exactly to ensure behavior doesn't change (even though it's prone to SQL injection, the prompt says "external behavior must not change").

    *   Wait, `_build_where_clause` should be a `@staticmethod` as well since the public methods are.

    *   `select`: `columns` can be list or str.
    *   `insert`: `data` is dict.
    *   `delete`: `where` is dict.
    *   `update`: `data` is dict, `where` is dict.

    Let's refine the helper methods.

    ```python
    @staticmethod
    def _build_where_clause(where):
        if not where:
            return ""
        where_str = " AND ".join([f"{k}='{v}'" for k, v in where.items()])
        return f" WHERE {where_str}"
    ```

    Wait, looking at `update`, the `SET` clause also uses `k='v'`.
    Maybe a helper for the `k='v'` part?
    `_format_pair(k, v)` -> `f"{k}='{v}'"`

    Let's check `insert` again. `insert` uses `'{v}'` for values, not `k='v'`.

    Refined logic:
    `_build_where_clause` handles the `WHERE` part.
    `_format_assignment` handles `k='v'`.

    Actually, keeping it simple with just `_build_where_clause` is probably the cleanest way to reduce the most duplication without over-engineering.

    *   `select`: `columns` logic is fine.
    *   `insert`: `columns` and `values` logic is fine.
    *   `delete`: uses `_build_where_clause`.
    *   `update`: uses `_format_assignment` (or just a list comp) and `_build_where_clause`.

    Let's double check the `select` docstring example:
    `SQLQueryBuilder.select('table1', columns = ["col1","col2"], where = {"age": 15})` -> `"SELECT col1, col2 FROM table1 WHERE age='15'"`
    My logic: `cols_str` becomes `"col1, col2"`. `_build_where_clause` becomes `" WHERE age='15'"`. Result: `"SELECT col1, col2 FROM table1 WHERE age='15'"`. Correct.

    `insert` example:
    `SQLQueryBuilder.insert('table1', {'name': 'Test', 'age': 14})` -> `"INSERT INTO table1 (name, age) VALUES ('Test', '14')"`
    My logic: `columns` = `"name, age"`. `values` = `"'Test', '14'"`. Result: `"INSERT INTO table1 (name, age) VALUES ('Test', '14')"`. Correct.

    `delete` example:
    `SQLQueryBuilder.delete('table1', {'name': 'Test', 'age': 14})` -> `"DELETE FROM table1 WHERE name='Test' AND age='14'"`
    My logic: `query` = `"DELETE FROM table1"`. `_build_where_clause` = `" WHERE name='Test' AND age='14'"`. Correct.

    `update` example:
    `SQLQueryBuilder.update('table1', {'name': 'Test2', 'age': 15}, where = {'name':'Test'})` -> `"UPDATE table1 SET name='Test2', age='15' WHERE name='Test'"`
    My logic: `set_clause` = `"name='Test2', age='15'"`. `_build_where_clause` = `" WHERE name='Test'"`. Correct.

    *   Remove duplication of `WHERE` clause logic.
    *   Improve readability by separating the clause construction.
    *   Maintain all public interfaces.

    One detail: The original code uses `if where:` which handles `None` and empty dict `{}`. My `_build_where_clause` should do the same.

    ```python
    @staticmethod
    def _build_where_clause(where):
        if not where:
            return ""
        return f" WHERE {' AND '.join([f'{k}=\'{v}\'' for k, v in where.items()])}"
    ```

    Wait, I can make a helper for the `k='v'` pattern since it's used in `update` and `where`.

    ```python
    @staticmethod
    def _format_kv(k, v):
        return f"{k}='{v}'"
    ```

    Then `_build_where_clause` uses `_format_kv`.
    And `update` uses `_format_kv`.

    Let's write the final code.</thought>```python
class SQLQueryBuilder:
    """
    This class provides to build SQL queries, including SELECT, INSERT, UPDATE, and DELETE statements. 
    """

    @staticmethod
    def _format_kv(k, v):
        """Helper to format key-value pairs as key='value'."""
        return f"{k}='{v}'"

    @staticmethod
    def _build_where_clause(where):
        """Helper to generate the WHERE clause from a dictionary."""
        if not where:
            return ""
        where_str = " AND ".join([SQLQueryBuilder._format_kv(k, v) for k, v in where.items()])
        return f" WHERE {where_str}"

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
        query = f"SELECT {cols_str} FROM {table}"
        return query + SQLQueryBuilder._build_where_clause(where)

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
        return query + SQLQueryBuilder._build_where_clause(where)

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
        set_clause = ", ".join([SQLQueryBuilder._format_kv(k, v) for k, v in data.items()])
        query = f"UPDATE {table} SET {set_clause}"
        return query + SQLQueryBuilder._build_where_clause(where)
```