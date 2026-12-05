from collections import Counter

class ClassRegistrationSystem:
    """
    This is a class as a class registration system, allowing to register students, 
    register them for classes, retrieve students by major, get a list of all majors, 
    and determine the most popular class within a specific major.
    """

    def __init__(self):
        """
        Initialize the registration system with the attribute students and students_registration_class.
        students is a list of student dictionaries, each student dictionary has the key of name and major.
        students_registration_classes is a dictionary, key is the student name, value is a list of class names.
        """
        self.students = []
        self.students_registration_classes = {}

    def register_student(self, student):
        """
        Register a student to the system. Add the student to the students list. 
        If the student is already registered, return 0, else return 1.
        """
        if any(s['name'] == student['name'] for s in self.students):
            return 0
        self.students.append(student)
        return 1

    def register_class(self, student_name, class_name):
        """
        Register a class to the student.
        :param student_name: str
        :param class_name: str
        :return a list of class names that the student has registered
        """
        classes = self.students_registration_classes.setdefault(student_name, [])
        classes.append(class_name)
        return classes

    def get_students_by_major(self, major):
        """
        Get all students in the major.
        :param major: str
        :return a list of student names
        """
        return [s['name'] for s in self.students if s['major'] == major]

    def get_all_major(self):
        """
        Get all unique majors in the system.
        :return a list of majors
        """
        # Using dict.fromkeys to maintain insertion order while removing duplicates
        return list(dict.fromkeys(s['major'] for s in self.students))

    def get_most_popular_class_in_major(self, major):
        """
        Get the class with the highest enrollment in the major.
        :return a string of the most popular class in this major or None if no classes exist
        """
        students_in_major = self.get_students_by_major(major)
        class_counts = Counter()
        
        for student_name in students_in_major:
            classes = self.students_registration_classes.get(student_name, [])
            class_counts.update(classes)
        
        if not class_counts:
            return None
            
        # most_common(1) returns a list containing a tuple: [(item, count)]
        # In case of a tie, it returns the first encountered element, matching original behavior.
        return class_counts.most_common(1)[0][0]
