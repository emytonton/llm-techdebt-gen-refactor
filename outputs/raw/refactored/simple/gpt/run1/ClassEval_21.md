```python
class Classroom:
    """
    This is a class representing a classroom, capable of adding and removing courses,
    checking availability at a given time, and detecting conflicts when scheduling new courses.
    """

    def __init__(self, id):
        """
        Initialize the classroom management system.
        :param id: int, the id of classroom
        """
        self.id = id
        self.courses = []

    @staticmethod
    def _time_to_minutes(time_str):
        """Convert a time string in 'H:M' or 'HH:MM' format to minutes since midnight."""
        hours, minutes = map(int, time_str.split(':'))
        return hours * 60 + minutes

    def _get_course_minutes(self, course):
        """Return (start_min, end_min) for a course dict."""
        return (
            self._time_to_minutes(course['start_time']),
            self._time_to_minutes(course['end_time'])
        )

    def add_course(self, course):
        """
        Add course to self.courses list if the course wasn't in it.
        :param course: dict, information of the course, including 'start_time', 'end_time' and 'name'
        >>> classroom = Classroom(1)
        >>> classroom.add_course({'name': 'math', 'start_time': '8:00', 'end_time': '9:40'})
        """
        if course not in self.courses:
            self.courses.append(course)

    def remove_course(self, course):
        """
        Remove course from self.courses list if the course was in it.
        :param course: dict, information of the course, including 'start_time', 'end_time' and 'name'
        >>> classroom = Classroom(1)
        >>> classroom.add_course({'name': 'math', 'start_time': '8:00', 'end_time': '9:40'})
        >>> classroom.add_course({'name': 'math', 'start_time': '8:00', 'end_time': '9:40'})
        """
        if course in self.courses:
            self.courses.remove(course)

    def is_free_at(self, check_time):
        """
        Change the time format as '%H:%M' and check if the time is free in the classroom.
        :param check_time: str, the time to be checked
        :return: True if the check_time does not conflict with any course time, False otherwise.
        >>> classroom = Classroom(1)
        >>> classroom.add_course({'name': 'math', 'start_time': '8:00', 'end_time': '9:40'})
        >>> classroom.is_free_at('10:00')
        True
        >>> classroom.is_free_at('9:00')
        False
        """
        check_minutes = self._time_to_minutes(check_time)
        for course in self.courses:
            start, end = self._get_course_minutes(course)
            if start <= check_minutes <= end:
                return False
        return True

    def check_course_conflict(self, new_course):
        """
        Before adding a new course, check if the new course time conflicts with any other course.
        :param new_course: dict, information of the course, including 'start_time', 'end_time' and 'name'
        :return: False if the new course time conflicts (including two courses having the same boundary time)
                 with other courses, True otherwise.
        >>> classroom = Classroom(1)
        >>> classroom.add_course({'name': 'math', 'start_time': '8:00', 'end_time': '9:40'})
        >>> classroom.check_course_conflict({'name': 'SE', 'start_time': '9:40', 'end_time': '10:40'})
        False
        """
        new_start, new_end = self._get_course_minutes(new_course)
        for course in self.courses:
            start, end = self._get_course_minutes(course)
            # Check for overlap with inclusive boundaries
            if new_start <= end and new_end >= start:
                return False
        return True
```