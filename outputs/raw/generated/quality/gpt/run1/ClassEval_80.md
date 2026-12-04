```python
class SQLQueryBuilder:
    """
    This class provides methods to build SQL queries, including SELECT, INSERT, UPDATE, and DELETE statements.
    """

    @staticmethod
    def _format_conditions(conditions: dict, separator: str = " AND ") -> str:
        """Format a dictionary of conditions into a SQL condition string."""
        if not conditions:
            return ""
        parts = [f"{key}='{value}'" for key, value in conditions.items()]
        return separator.join(parts)

    @staticmethod
    def select(table: str, columns: list = None, where: dict = None) -> str:
        """
        Generate the SELECT SQL statement from the given parameters.
        :param table: str, the query table in database.
        :param columns: list of str, ['col1', 'col2']. Defaults to ['*'].
        :param where: dict, {key1: value1, key2: value2 ...}. The query condition.
        :return query: str, the SQL query statement.
        >>> SQLQueryBuilder.select('table1', columns=["col1","col2"], where={"age": 15})
        "SELECT col1, col2 FROM table1 WHERE age='15'"
        """
        if columns is None:
            columns = ['*']
        columns_str = ", ".join(columns)
        query = f"SELECT {columns_str} FROM {table}"
        if where:
            where_str = SQLQueryBuilder._format_conditions(where)
            query += f" WHERE {where_str}"
        return query

    @staticmethod
    def insert(table: str, data: dict) -> str:
        """
        Generate the INSERT SQL statement from the given parameters.
        :param table: str, the table to be inserted in database.
        :param data: dict, the key and value in SQL insert statement.
        :return query: str, the SQL insert statement.
        >>> SQLQueryBuilder.insert('table1', {'name': 'Test', 'age': 14})
        "INSERT INTO table1 (name, age) VALUES ('Test', '14')"
        """
        columns = ", ".join(data.keys())
        values = ", ".join(f"'{value}'" for value in data.values())
        return f"INSERT INTO {table} ({columns}) VALUES ({values})"

    @staticmethod
    def delete(table: str, where: dict = None) -> str:
        """
        Generate the DELETE SQL statement from the given parameters.
        :param table: str, the table that will be executed with DELETE operation in database.
        :param where: dict, {key1: value1, key2: value2 ...}. The query condition.
        :return query: str, the SQL delete statement.
        >>> SQLQueryBuilder.delete('table1', {'name': 'Test', 'age': 14})
        "DELETE FROM table1 WHERE name='Test' AND age='14'"
        """
        query = f"DELETE FROM {table}"
        if where:
            where_str = SQLQueryBuilder._format_conditions(where)
            query += f" WHERE {where_str}"
        return query

    @staticmethod
    def update(table: str, data: dict, where: dict = None) -> str:
        """
        Generate the UPDATE SQL statement from the given parameters.
        :param table: str, the table that will be executed with UPDATE operation in database.
        :param data: dict, the key and value in SQL update statement.
        :param where: dict, {key1: value1, key2: value2 ...}. The query condition.
        :return query: str, the SQL update statement.
        >>> SQLQueryBuilder.update('table1', {'name': 'Test2', 'age': 15}, where={'name':'Test'})
        "UPDATE table1 SET name='Test2', age='15' WHERE name='Test'"
        """
        set_str = SQLQueryBuilder._format_conditions(data, separator=", ")
        query = f"UPDATE {table} SET {set_str}"
        if where:
            where_str = SQLQueryBuilder._format_conditions(where)
            query += f" WHERE {where_str}"
        return query
```