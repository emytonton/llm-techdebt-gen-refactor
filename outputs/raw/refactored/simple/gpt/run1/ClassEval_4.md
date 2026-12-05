```python
from dataclasses import dataclass, field
from typing import Dict, List, Optional


FAILING_THRESHOLD = 60


@dataclass
class Student:
    """Represents a student with their courses and scores."""
    name: str
    grade: int
    major: str
    courses: Dict[str, int] = field(default_factory=dict)

    def add_course_score(self, course: str, score: int) -> None:
        """Add or update a course score for this student."""
        self.courses[course] = score

    def get_gpa(self) -> Optional[float]:
        """Calculate the student's GPA (average of all course scores)."""
        if not self.courses:
            return None
        return sum(self.courses.values()) / len(self.courses)

    def has_failing_course(self) -> bool:
        """Check if the student has any course score below the failing threshold."""
        return any(score < FAILING_THRESHOLD for score in self.courses.values())

    def get_course_score(self, course: str) -> Optional[int]:
        """Get the score for a specific course, if it exists."""
        return self.courses.get(course)


class AssessmentSystem:
    """
    A student assessment system that supports adding students, recording course scores,
    calculating GPAs, and querying student/course statistics.
    """

    def __init__(self) -> None:
        """Initialize the assessment system with an empty student registry."""
        self._students: Dict[str, Student] = {}

    def add_student(self, name: str, grade: int, major: str) -> None:
        """
        Add a new student to the system.

        :param name: Student's name (used as unique identifier)
        :param grade: Student's grade level
        :param major: Student's major
        >>> system = AssessmentSystem()
        >>> system.add_student('student 1', 3, 'SE')
        >>> system._students
        {'student 1': Student(name='student 1', grade=3, major='SE', courses={})}
        """
        self._students[name] = Student(name=name, grade=grade, major=major)

    def add_course_score(self, name: str, course: str, score: int) -> None:
        """
        Add a course score for an existing student.

        :param name: Student's name
        :param course: Course name
        :param score: Course score
        >>> system = AssessmentSystem()
        >>> system.add_student('student 1', 3, 'SE')
        >>> system.add_course_score('student 1', 'math', 94)
        >>> system._students['student 1'].courses
        {'math': 94}
        """
        student = self._students.get(name)
        if student is not None:
            student.add_course_score(course, score)

    def get_gpa(self, name: str) -> Optional[float]:
        """
        Get the GPA (average course score) for a student.

        :param name: Student's name
        :return: Average score as float, or None if student not found or has no courses
        >>> system = AssessmentSystem()
        >>> system.add_student('student 1', 3, 'SE')
        >>> system.add_course_score('student 1', 'math', 94)
        >>> system.add_course_score('student 1', 'Computer Network', 92)
        >>> system.get_gpa('student 1')
        93.0
        """
        student = self._students.get(name)
        if student is None:
            return None
        return student.get_gpa()

    def get_all_students_with_fail_course(self) -> List[str]:
        """
        Get all students who have at least one course score below 60.

        :return: List of student names with failing courses
        >>> system = AssessmentSystem()
        >>> system.add_student('student 1', 3, 'SE')
        >>> system.add_course_score('student 1', 'Society', 59)
        >>> system.get_all_students_with_fail_course()
        ['student 1']
        """
        return [
            student.name
            for student in self._students.values()
            if student.has_failing_course()
        ]

    def get_course_average(self, course: str) -> Optional[float]:
        """
        Get the average score for a specific course across all students.

        :param course: Course name
        :return: Average score as float, or None if no student has a score for this course
        """
        scores = [
            student.get_course_score(course)
            for student in self._students.values()
        ]
        valid_scores = [score for score in scores if score is not None]
        if not valid_scores:
            return None
        return sum(valid_scores) / len(valid_scores)

    def get_top_student(self) -> Optional[str]:
        """
        Find the student with the highest GPA.

        :return: Name of the student with the highest GPA, or None if no student has a GPA
        >>> system = AssessmentSystem()
        >>> system.add_student('student 1', 3, 'SE')
        >>> system.add_student('student 2', 2, 'SE')
        >>> system.add_course_score('student 1', 'Computer Network', 92)
        >>> system.add_course_score('student 2', 'Computer Network', 97)
        >>> system.get_top_student()
        'student 2'
        """
        top_student: Optional[str] = None
        top_gpa: float = -1.0

        for student in self._students.values():
            gpa = student.get_gpa()
            if gpa is not None and gpa > top_gpa:
                top_gpa = gpa
                top_student = student.name

        return top_student
```