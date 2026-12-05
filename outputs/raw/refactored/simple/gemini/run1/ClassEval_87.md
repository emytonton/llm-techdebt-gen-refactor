```python
import datetime

class TimeUtils:
    """
    This is a time util class, including getting the current time and date, adding seconds to a datetime, 
    converting between strings and datetime objects, calculating the time difference in minutes, 
    and formatting a datetime object.
    """

    _DEFAULT_DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"
    _TIME_FORMAT = "%H:%M:%S"
    _DATE_FORMAT = "%Y-%m-%d"

    def __init__(self):
        """
        Get the current datetime
        """
        self.datetime = datetime.datetime.now()

    def get_current_time(self):
        """
        Return the current time in the format of '%H:%M:%S'
        :return: string
        """
        return self.datetime.strftime(self._TIME_FORMAT)

    def get_current_date(self):
        """
        Return the current date in the format of "%Y-%m-%d"
        :return: string
        """
        return self.datetime.strftime(self._DATE_FORMAT)

    def add_seconds(self, seconds):
        """
        Add the specified number of seconds to the current time
        :param seconds: int, number of seconds to add
        :return: string, time after adding the specified number of seconds in the format '%H:%M:%S'
        """
        new_dt = self.datetime + datetime.timedelta(seconds=seconds)
        return new_dt.strftime(self._TIME_FORMAT)

    def string_to_datetime(self, string):
        """
        Convert the time string to a datetime instance
        :param string: string, string before converting format
        :return: datetime instance
        """
        try:
            return datetime.datetime.strptime(string, self._DEFAULT_DATETIME_FORMAT)
        except ValueError:
            parts = string.replace("/", "-").split()
            date_parts = [int(p) for p in parts[0].split("-")]
            time_parts = [int(p) for p in parts[1].split(":")]
            return datetime.datetime(*(date_parts + time_parts))

    def datetime_to_string(self, datetime_obj):
        """
        Convert a datetime instance to a string
        :param datetime_obj: the datetime instance to convert
        :return: string, converted time string
        """
        return datetime_obj.strftime(self._DEFAULT_DATETIME_FORMAT)

    def get_minutes(self, string_time1, string_time2):
        """
        Calculate how many minutes have passed between two times, and round the results to the nearest
        :return: int, the number of minutes between two times, rounded off
        """
        dt1 = self.string_to_datetime(string_time1)
        dt2 = self.string_to_datetime(string_time2)
        diff = dt2 - dt1
        return round(diff.total_seconds() / 60.0)

    def get_format_time(self, year, month, day, hour, minute, second):
        """
        get format time
        :param year: int
        :param month: int
        :param day: int
        :param hour: int
        :param minute: int
        :param second: int
        :return: formatted time string
        """
        dt = datetime.datetime(year, month, day, hour, minute, second)
        return self.datetime_to_string(dt)
```