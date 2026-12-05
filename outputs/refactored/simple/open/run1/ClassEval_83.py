import sqlite3

class StudentDatabaseProcessor:
    """
    This is a class with database operation, including inserting student information, 
    searching for student information by name, and deleting student information by name.
    """

    _TABLE_NAME = "students"
    _CREATE_TABLE_SQL = f'''
        CREATE TABLE IF NOT EXISTS {_TABLE_NAME} (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age INTEGER,
            gender TEXT,
            grade INTEGER
        )
    '''

    def __init__(self, database_name):
        """
        Initializes the StudentDatabaseProcessor object with the specified database name.
        :param database_name: str, the name of the SQLite database.
        """
        self.database_name = database_name

    def _execute_query(self, query, params=(), fetch=False):
        """
        Helper method to handle database connection, execution, and resource cleanup.
        """
        conn = sqlite3.connect(self.database_name)
        try:
            with conn:
                cursor = conn.cursor()
                cursor.execute(query, params)
                return cursor.fetchall() if fetch else None
        finally:
            conn.close()

    def create_student_table(self):
        """
        Creates a "students" table in the database if it does not exist already.
        Fields include ID of type int, name of type str, age of type int, gender of type str, and grade of type int
        :return: None
        >>> processor = StudentDatabaseProcessor("students.db")
        >>> processor.create_student_table()
        """
        self._execute_query(self._CREATE_TABLE_SQL)

    def insert_student(self, student_data):
        """
        Inserts a new student into the "students" table.
        :param student_data: dict, a dictionary containing the student's information (name, age, gender, grade).
        :return: None
        >>> processor = StudentDatabaseProcessor("students.db")
        >>> processor.create_student_table()
        >>> student_data = {'name': 'John', 'age': 15, 'gender': 'Male', 'grade': 9}
        >>> processor.insert_student(student_data)
        """
        query = f"INSERT INTO {self._TABLE_NAME} (name, age, gender, grade) VALUES (?, ?, ?, ?)"
        params = (
            student_data['name'], 
            student_data['age'], 
            student_data['gender'], 
            student_data['grade']
        )
        self._execute_query(query, params)

    def search_student_by_name(self, name):
        """
        Searches for a student in the "students" table by their name.
        :param name: str, the name of the student to search for.
        :return: list of tuples, the rows from the "students" table that match the search criteria.
        >>> processor = StudentDatabaseProcessor("students.db")
        >>> processor.create_student_table()
        >>> result = processor.search_student_by_name("John")
        """
        query = f"SELECT * FROM {self._TABLE_NAME} WHERE name = ?"
        return self._execute_query(query, (name,), fetch=True)

    def delete_student_by_name(self, name):
        """
        Deletes a student from the "students" table by their name.
        :param name: str, the name of the student to delete.
        :return: None
        >>> processor = StudentDatabaseProcessor("students.db")
        >>> processor.create_student_table()
        >>> student_data = {'name': 'John', 'age': 15, 'gender': 'Male', 'grade': 9}
        >>> processor.insert_student(student_data)
        >>> processor.delete_student_by_name("John")
        """
        query = f"DELETE FROM {self._TABLE_NAME} WHERE name = ?"
        self._execute_query(query, (name,))
