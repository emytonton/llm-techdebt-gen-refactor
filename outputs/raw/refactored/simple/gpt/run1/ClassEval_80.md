```python
class SQLQueryBuilder:
    """
    This class provides methods to build SQL queries, including SELECT, INSERT, UPDATE, and DELETE statements.
    """

    @staticmethod
    def _format_value(value) -> str:
        """Format a value for SQL query - wraps in single quotes."""
        return f"'{value}'"

    @staticmethod
    def _build_where_clause(where: dict | None) -> str:
        """Build WHERE clause from dictionary of conditions."""
        if not where:
            return ""
        conditions = [f"{key}={SQLQueryBuilder._format_value(value)}" for key, value in where.items()]
        return f" WHERE {' AND '.join(conditions)}"

    @staticmethod
    def _build_set_clause(data: dict) -> str:
        """Build SET clause for UPDATE statements."""
        return ", ".join(f"{key}={SQLQueryBuilder._format_value(value)}" for key, value in data.items())

    @staticmethod
    def _format_columns(columns: str | list[str]) -> str:
        """Format columns for SELECT statement."""
        if columns == '*':
            return '*'
        return ", ".join(columns)

    @staticmethod
    def select(table: str, columns: str | list[str] = '*', where: dict | None = None) -> str:
        """
        Generate the SELECT SQL statement from the given parameters.
        :param table: str, the query table in database.
        :param columns: list of str, ['col1', 'col2'] or '*' for all columns.
        :param where: dict, {key1: value1, key2: value2 ...}. The query condition.
        :return query: str, the SQL query statement.
        >>> SQLQueryBuilder.select('table1', columns = ["col1","col2"], where = {"age": 15})
        "SELECT col1, col2 FROM table1 WHERE age='15'"
        """
        cols = SQLQueryBuilder._format_columns(columns)
        query = f"SELECT {cols} FROM {table}"
        query += SQLQueryBuilder._build_where_clause(where)
        return query

    @staticmethod
    def insert(table: str, data: dict) -> str:
        """
        Generate the INSERT SQL statement from the given parameters.
        :param table: str, the table to be inserted in database.
        :param data: dict, the key and value in SQL insert statement
        :return query: str, the SQL insert statement.
        >>> SQLQueryBuilder.insert('table1', {'name': 'Test', 'age': 14})
        "INSERT INTO table1 (name, age) VALUES ('Test', '14')"
        """
        columns = ", ".join(data.keys())
        values = ", ".join(SQLQueryBuilder._format_value(value) for value in data.values())
        return f"INSERT INTO {table} ({columns}) VALUES ({values})"

    @staticmethod
    def delete(table: str, where: dict | None = None) -> str:
        """
        Generate the DELETE SQL statement from the given parameters.
        :param table: str, the table that will be executed with DELETE operation in database
        :param where: dict, {key1: value1, key2: value2 ...}. The query condition.
        :return query: str, the SQL delete statement.
        >>> SQLQueryBuilder.delete('table1', {'name': 'Test', 'age': 14})
        "DELETE FROM table1 WHERE name='Test' AND age='14'"
        """
        query = f"DELETE FROM {table}"
        query += SQLQueryBuilder._build_where_clause(where)
        return query

    @staticmethod
    def update(table: str, data: dict, where: dict | None = None) -> str:
        """
        Generate the UPDATE SQL statement from the given parameters.
        :param table: str, the table that will be executed with UPDATE operation in database
        :param data: dict, the key and value in SQL update statement
        :param where: dict, {key1: value1, key2: value2 ...}. The query condition.
        >>> SQLQueryBuilder.update('table1', {'name': 'Test2', 'age': 15}, where = {'name':'Test'})
        "UPDATE table1 SET name='Test2', age='15' WHERE name='Test'"
        """
        set_clause = SQLQueryBuilder._build_set_clause(data)
        query = f"UPDATE {table} SET {set_clause}"
        query += SQLQueryBuilder._build_where_clause(where)
        return query
```