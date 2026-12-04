```python
from collections import defaultdict
from typing import List, Dict, Optional, Set


class ClassRegistrationSystem:
    """
    A class registration system allowing student registration, class enrollment,
    and querying of student/class information by major.
    """

    def __init__(self) -> None:
        """
        Initialize the registration system with internal data structures.
        """
        self.students: List[Dict[str, str]] = []
        self.students_registration_classes: Dict[str, List[str]] = {}
        self._student_names: Set[str] = set()
        self._major_to_students: Dict[str, List[str]] = defaultdict(list)
        self._majors_order: List[str] = []
        self._majors_set: Set[str] = set()

    def register_student(self, student: Dict[str, str]) -> int:
        """
        Register a student to the system.

        :param student: Dictionary with keys 'name' and 'major'.
        :return: 1 if registration successful, 0 if student name already exists.
        """
        name = student['name']
        if name in self._student_names:
            return 0

        self.students.append(student)
        self._student_names.add(name)
        self.students_registration_classes[name] = []

        major = student['major']
        self._major_to_students[major].append(name)
        if major not in self._majors_set:
            self._majors_set.add(major)
            self._majors_order.append(major)

        return 1

    def register_class(self, student_name: str, class_name: str) -> List[str]:
        """
        Register a class for a student.

        :param student_name: Name of the student.
        :param class_name: Name of the class.
        :return: Updated list of classes for the student.
        """
        if student_name not in self.students_registration_classes:
            self.students_registration_classes[student_name] = []

        self.students_registration_classes[student_name].append(class_name)
        return self.students_registration_classes[student_name]

    def get_students_by_major(self, major: str) -> List[str]:
        """
        Get all student names registered in a specific major.

        :param major: Major to filter by.
        :return: List of student names in the major (registration order).
        """
        return self._major_to_students.get(major, [])[:]

    def get_all_major(self) -> List[str]:
        """
        Get all unique majors in the system in order of first appearance.

        :return: List of majors.
        """
        return self._majors_order[:]

    def get_most_popular_class_in_major(self, major: str) -> Optional[str]:
        """
        Get the class with the highest enrollment in a major.
        Ties are broken by lexicographically largest class name.

        :param major: Major to analyze.
        :return: Most popular class name, or None if no classes registered.
        """
        students_in_major = self.get_students_by_major(major)
        class_counts: Dict[str, int] = {}

        for student_name in students_in_major:
            classes = self.students_registration_classes.get(student_name, [])
            for cls in classes:
                class_counts[cls] = class_counts.get(cls, 0) + 1

        if not class_counts:
            return None

        # max with key (count, class_name) ensures tie-break by largest class name
        most_popular = max(class_counts.items(), key=lambda item: (item[1], item[0]))[0]
        return most_popular
```