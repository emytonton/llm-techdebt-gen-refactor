```python
import datetime
from typing import Optional


class TimeUtils:
    """
    Utility class for time and date operations.

    Provides methods to get current time/date, add seconds, convert between strings
    and datetime objects, calculate minute differences, and format datetime objects.
    """

    # Format constants
    _TIME_FORMAT = '%H:%M:%S'
    _DATE_FORMAT = '%Y-%m-%d'
    _DATETIME_FORMAT = '%Y-%m-%d %H:%M:%S'

    def __init__(self) -> None:
        """
        Capture the current datetime at instantiation.
        All instance methods that rely on 'now' will use this fixed timestamp.
        """
        self._captured_datetime = datetime.datetime.now()

    def get_current_time(self) -> str:
        """
        Return the captured current time in the format '%H:%M:%S'.

        :return: string representation of the time.
        >>> timeutils = TimeUtils()
        >>> isinstance(timeutils.get_current_time(), str)
        True
        """
        return self._captured_datetime.strftime(self._TIME_FORMAT)

    def get_current_date(self) -> str:
        """
        Return the captured current date in the format '%Y-%m-%d'.

        :return: string representation of the date.
        >>> timeutils = TimeUtils()
        >>> isinstance(timeutils.get_current_date(), str)
        True
        """
        return self._captured_datetime.strftime(self._DATE_FORMAT)

    def add_seconds(self, seconds: int) -> str:
        """
        Add the specified number of seconds to the captured datetime
        and return the resulting time in '%H:%M:%S' format.

        :param seconds: number of seconds to add (can be negative).
        :return: formatted time string after addition.
        >>> timeutils = TimeUtils()
        >>> isinstance(timeutils.add_seconds(600), str)
        True
        """
        new_time = self._captured_datetime + datetime.timedelta(seconds=seconds)
        return new_time.strftime(self._TIME_FORMAT)

    def string_to_datetime(self, string: str) -> datetime.datetime:
        """
        Convert a datetime string to a datetime instance.

        Expected format: 'YYYY-M-D H:M:S' where month, day, hour, minute, second
        can be one or two digits. The date and time parts are separated by a space.

        :param string: datetime string to parse.
        :return: corresponding datetime instance.
        >>> timeutils = TimeUtils()
        >>> timeutils.string_to_datetime("2001-7-18 1:1:1")
        datetime.datetime(2001, 7, 18, 1, 1, 1)
        """
        # Split into date and time parts
        try:
            date_part, time_part = string.strip().split(' ')
        except ValueError:
            raise ValueError(f"Invalid datetime string format: '{string}'. Expected 'YYYY-M-D H:M:S'")

        # Parse date components
        try:
            year_str, month_str, day_str = date_part.split('-')
            year, month, day = int(year_str), int(month_str), int(day_str)
        except ValueError:
            raise ValueError(f"Invalid date part in '{string}'. Expected 'YYYY-M-D'")

        # Parse time components
        try:
            hour_str, minute_str, second_str = time_part.split(':')
            hour, minute, second = int(hour_str), int(minute_str), int(second_str)
        except ValueError:
            raise ValueError(f"Invalid time part in '{string}'. Expected 'H:M:S'")

        return datetime.datetime(year, month, day, hour, minute, second)

    def datetime_to_string(self, datetime_obj: datetime.datetime) -> str:
        """
        Convert a datetime instance to a string in '%Y-%m-%d %H:%M:%S' format.

        :param datetime_obj: datetime instance to convert.
        :return: formatted datetime string.
        >>> timeutils = TimeUtils()
        >>> dt = datetime.datetime(2023, 6, 14, 19, 30, 3)
        >>> timeutils.datetime_to_string(dt)
        '2023-06-14 19:30:03'
        """
        return datetime_obj.strftime(self._DATETIME_FORMAT)

    def get_minutes(self, string_time1: str, string_time2: str) -> int:
        """
        Calculate the absolute difference in minutes between two datetime strings,
        rounded to the nearest minute.

        :param string_time1: first datetime string.
        :param string_time2: second datetime string.
        :return: rounded minute difference as integer.
        >>> timeutils = TimeUtils()
        >>> timeutils.get_minutes("2001-7-18 1:1:1", "2001-7-18 2:1:1")
        60
        """
        dt1 = self.string_to_datetime(string_time1)
        dt2 = self.string_to_datetime(string_time2)
        diff_seconds = abs((dt2 - dt1).total_seconds())
        minutes = diff_seconds / 60
        return int(round(minutes))

    def get_format_time(
        self,
        year: int,
        month: int,
        day: int,
        hour: int,
        minute: int,
        second: int
    ) -> str:
        """
        Create a datetime from components and return it as a formatted string
        in '%Y-%m-%d %H:%M:%S' format.

        :param year: year component.
        :param month: month component (1-12).
        :param day: day component (1-31).
        :param hour: hour component (0-23).
        :param minute: minute component (0-59).
        :param second: second component (0-59).
        :return: formatted datetime string.
        >>> timeutils = TimeUtils()
        >>> timeutils.get_format_time(2001, 7, 18, 1, 1, 1)
        '2001-07-18 01:01:01'
        """
        dt = datetime.datetime(year, month, day, hour, minute, second)
        return dt.strftime(self._DATETIME_FORMAT)
```