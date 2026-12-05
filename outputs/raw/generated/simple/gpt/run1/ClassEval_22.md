```python
class ClassRegistrationSystem:
    """
    This is a class as a class registration system, allowing to register students, register them for classes, retrieve students by major, get a list of all majors, and determine the most popular class within a specific major.
    """

    def __init__(self):
        """
        Initialize the registration system with the attribute students and students_registration_class.
        students is a list of student dictionaries, each student dictionary has the key of name and major.
        students_registration_class is a dictionaries, key is the student name, value is a list of class names
        """
        self.students = []
        self.students_registration_classes = {}

    def register_student(self, student):
        """
        register a student to the system, add the student to the students list, if the student is already registered, return 0, else return 1
        """
        # Check if student with the same name already exists
        for s in self.students:
            if s['name'] == student['name']:
                return 0
        # Add student to the list
        self.students.append(student)
        # Initialize class registration list for the student
        self.students_registration_classes[student['name']] = []
        return 1

    def register_class(self, student_name, class_name):
        """
        register a class to the student.
        :param student_name: str
        :param class_name: str
        :return a list of class names that the student has registered
        >>> registration_system = ClassRegistrationSystem()
        >>> registration_system.register_class(student_name="John", class_name="CS101")
        >>> registration_system.register_class(student_name="John", class_name="CS102")
        ["CS101", "CS102"]
        """
        # If student not in registration dict, initialize (allows registering class before student registration)
        if student_name not in self.students_registration_classes:
            self.students_registration_classes[student_name] = []
        # Append the class
        self.students_registration_classes[student_name].append(class_name)
        # Return the updated list
        return self.students_registration_classes[student_name]

    def get_students_by_major(self, major):
        """
        get all students in the major
        :param major: str
        :return a list of student name
        >>> registration_system = ClassRegistrationSystem()
        >>> student1 = {"name": "John", "major": "Computer Science"}
        >>> registration_system.register_student(student1)
        >>> registration_system.get_students_by_major("Computer Science")
        ["John"]
        """
        result = []
        for student in self.students:
            if student['major'] == major:
                result.append(student['name'])
        return result

    def get_all_major(self):
        """
        get all majors in the system
        :return a list of majors
        >>> registration_system = ClassRegistrationSystem()
        >>> registration_system.students = [{"name": "John", "major": "Computer Science"}]
        >>> registration_system.get_all_major()
        ["Computer Science"]
        """
        majors = []
        seen = set()
        for student in self.students:
            major = student['major']
            if major not in seen:
                seen.add(major)
                majors.append(major)
        return majors

    def get_most_popular_class_in_major(self, major):
        """
        get the class with the highest enrollment in the major.
        :return  a string of the most popular class in this major
        >>> registration_system = ClassRegistrationSystem()
        >>> registration_system.students = [{"name": "John", "major": "Computer Science"},
        ...                                  {"name": "Bob", "major": "Computer Science"},
        ...                                  {"name": "Alice", "major": "Computer Science"}]
        >>> registration_system.students_registration_classes = {"John": ["Algorithms", "Data Structures"],
        ...                                                       "Bob": ["Operating Systems", "Data Structures", "Algorithms"]}
        >>> registration_system.get_most_popular_class_in_major("Computer Science")
        'Data Structures'
        """
        # Get students in the major
        students_in_major = self.get_students_by_major(major)
        # Count class frequencies
        class_counts = {}
        for student_name in students_in_major:
            classes = self.students_registration_classes.get(student_name, [])
            for cls in classes:
                class_counts[cls] = class_counts.get(cls, 0) + 1
        
        if not class_counts:
            return None  # or could return empty string, but spec expects a string
        
        # Find class with highest count; tie-break by lexicographically largest class name
        # Using max with key (count, class_name) ensures that for equal counts, the larger class name wins.
        most_popular = max(class_counts.items(), key=lambda item: (item[1], item[0]))[0]
        return most_popular
```