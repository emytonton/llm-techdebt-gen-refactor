from datetime import datetime, timedelta

class CalendarUtil:
    """
    This is a class as CalendarUtil that provides functionalities to manage calendar events, 
    schedule appointments, and perform conflict checks.
    """

    def __init__(self):
        """
        Initialize the calendar with an empty list of events.
        """
        self.events = []

    def add_event(self, event):
        """
        Add an event to the calendar.
        :param event: The event to be added to the calendar, dict.
        """
        self.events.append(event)

    def remove_event(self, event):
        """
        Remove an event from the calendar.
        :param event: The event to be removed from the calendar, dict.
        """
        if event in self.events:
            self.events.remove(event)

    def get_events(self, date):
        """
        Get all events on a given date.
        :param date: The date to get events for, datetime.
        :return: A list of events on the given date, list.
        """
        target_date = date.date()
        return [event for event in self.events if event['date'].date() == target_date]

    def is_available(self, start_time, end_time):
        """
        Check if the calendar is available for a given time slot.
        :param start_time: The start time of the time slot, datetime.
        :param end_time: The end time of the time slot, datetime.
        :return: True if the calendar is available for the given time slot, False otherwise, bool.
        """
        for event in self.events:
            event_start = event.get('start_time')
            event_end = event.get('end_time')
            if event_start and event_end:
                # Overlap occurs if the max of start times is less than the min of end times
                if max(start_time, event_start) < min(end_time, event_end):
                    return False
        return True

    def get_available_slots(self, date):
        """
        Get all available time slots on a given date.
        :param date: The date to get available time slots for, datetime.
        :return: A list of available time slots on the given date, list.
        """
        day_start = datetime(date.year, date.month, date.day)
        day_end = day_start + timedelta(days=1)
        
        # Get events for the day and sort them by start time
        events_today = sorted(self.get_events(day_start), key=lambda x: x.get('start_time', x['date']))
        
        available_slots = []
        current_time = day_start
        
        for event in events_today:
            start = event.get('start_time', event['date'])
            end = event.get('end_time')
            
            if start > current_time:
                available_slots.append((current_time, start))
            
            if end:
                current_time = max(current_time, end)
        
        if current_time < day_end:
            available_slots.append((current_time, day_end))
            
        return available_slots

    def get_upcoming_events(self, num_events):
        """
        Get the next n upcoming events from a given date.
        :param num_events: The number of upcoming events to get, int.
        :return: A list of the next n upcoming events, list.
        """
        # Sort events by start_time (fallback to date if start_time is missing)
        sorted_events = sorted(self.events, key=lambda x: x.get('start_time', x.get('date')))
        return sorted_events[:num_events]
