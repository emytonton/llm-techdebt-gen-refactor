class AssessmentSystem:
    """
    This is a class as an student assessment system, which supports add student, 
    add course score, calculate GPA, and other functions for students and courses.
    """

    def __init__(self):
        """
        Initialize the students dict in assessment system.
        """
        self.students = {}

    def add_student(self, name, grade, major):
        """
        Add a new student into self.students dict
        :param name: str, student name
        :param grade: int, student grade
        :param major: str, student major
        """
        self.students[name] = {
            'name': name,
            'grade': grade,
            'major': major,
            'courses': {}
        }

    def add_course_score(self, name, course, score):
        """
        Add score of specific course for student in self.students
        :param name: str, student name
        :param course: str, course name
        :param score: int, course score
        """
        if name in self.students:
            self.students[name]['courses'][course] = score

    def get_gpa(self, name):
        """
        Get average grade of one student.
        :param name: str, student name
        :return: if name is in students and this students have courses grade, return average grade(float)
                    or None otherwise
        """
        if name not in self.students:
            return None
        
        scores = self.students[name]['courses'].values()
        return self._calculate_average(scores)

    def get_all_students_with_fail_course(self):
        """
        Get all students who have any score below 60
        :return: list of str, student name
        """
        return [
            name for name, data in self.students.items()
            if any(score < 60 for score in data['courses'].values())
        ]

    def get_course_average(self, course):
        """
        Get the average score of a specific course.
        :param course: str, course name
        :return: float, average scores of this course if anyone have score of this course, 
                 or None if nobody have records.
        """
        scores = [
            data['courses'][course] 
            for data in self.students.values() 
            if course in data['courses']
        ]
        return self._calculate_average(scores)

    def get_top_student(self):
        """
        Calculate every student's gpa with get_gpa method, and find the student with highest gpa
        :return: str, name of student whose gpa is highest
        """
        # Create a list of (name, gpa) tuples for students who have a valid GPA
        student_gpas = [
            (name, self.get_gpa(name)) 
            for name in self.students 
            if self.get_gpa(name) is not None
        ]
        
        if not student_gpas:
            return None
            
        # Return the name of the student with the maximum GPA
        return max(student_gpas, key=lambda item: item[1])[0]

    def _calculate_average(self, values):
        """
        Helper method to calculate the average of a collection of numbers.
        :param values: iterable of numbers
        :return: float average or None if values is empty
        """
        if not values:
            return None
        return sum(values) / len(values)
