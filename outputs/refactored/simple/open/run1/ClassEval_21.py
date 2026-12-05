from datetime import datetime
from typing import List, Dict

class Classroom:
    """
    This is a class representing a classroom, capable of adding and removing courses, 
    checking availability at a given time, and detecting conflicts when scheduling new courses.
    """

    TIME_FORMAT = '%H:%M'

    def __init__(self, id: int):
        """
        Initialize the classroom management system.
        :param id: int, the id of classroom
        """
        self.id = id
        self.courses: List[Dict[str, str]] = []

    def add_course(self, course: Dict[str, str]) -> None:
        """
        Add course to self.courses list if the course wasn't in it.
        :param course: dict, information of the course, including 'start_time', 'end_time' and 'name'
        >>> classroom = Classroom(1)
        >>> classroom.add_course({'name': 'math', 'start_time': '8:00', 'end_time': '9:40'})
        """
        if course not in self.courses:
            self.courses.append(course)

    def remove_course(self, course: Dict[str, str]) -> None:
        """
        Remove course from self.courses list if the course was in it.
        :param course: dict, information of the course, including 'start_time', 'end_time' and 'name'
        >>> classroom = Classroom(1)
        >>> classroom.add_course({'name': 'math', 'start_time': '8:00', 'end_time': '9:40'})
        >>> classroom.remove_course({'name': 'math', 'start_time': '8:00', 'end_time': '9:40'})
        """
        if course in self.courses:
            self.courses.remove(course)

    def is_free_at(self, check_time: str) -> bool:
        """
        Check if the classroom is free at a specific time.
        :param check_time: str, the time need to be checked in '%H:%M' format
        :return: True if the check_time does not conflict with every course time, or False otherwise.
        >>> classroom = Classroom(1)
        >>> classroom.add_course({'name': 'math', 'start_time': '8:00', 'end_time': '9:40'})
        >>> classroom.is_free_at('10:00')
        True
        >>> classroom.is_free_at('9:00')
        False
        """
        check_t = self._parse_time(check_time)
        for course in self.courses:
            start_t = self._parse_time(course['start_time'])
            end_t = self._parse_time(course['end_time'])
            # If the check_time falls within the course duration (inclusive of boundaries)
            if start_t <= check_t <= end_t:
                return False
        return True

    def check_course_conflict(self, new_course: Dict[str, str]) -> bool:
        """
        Before adding a new course, check if the new course time conflicts with any other course.
        :param new_course: dict, information of the course, including 'start_time', 'end_time' and 'name'
        :return: False if the new course time conflicts (including boundary overlap) with other courses, or True otherwise.
        >>> classroom = Classroom(1)
        >>> classroom.add_course({'name': 'math', 'start_time': '8:00', 'end_time': '9:40'})
        >>> classroom.check_course_conflict({'name': 'SE', 'start_time': '9:40', 'end_time': '10:40'})
        False
        """
        new_start = self._parse_time(new_course['start_time'])
        new_end = self._parse_time(new_course['end_time'])
        
        for course in self.courses:
            curr_start = self._parse_time(course['start_time'])
            curr_end = self._parse_time(course['end_time'])
            
            # Two intervals [s1, e1] and [s2, e2] conflict if max(s1, s2) <= min(e1, e2)
            if max(new_start, curr_start) <= min(new_end, curr_end):
                return False
        return True

    def _parse_time(self, time_str: str) -> datetime:
        """
        Helper method to parse time strings into datetime objects.
        """
        return datetime.strptime(time_str, self.TIME_FORMAT)
