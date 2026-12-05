<thought>*   Class: `Hotel`
    *   Attributes:
        *   `name`: Hotel name (str).
        *   `available_rooms`: Dictionary mapping room type (str) to count (int).
        *   `booked_rooms`: Dictionary mapping room type (str) to another dictionary mapping guest name (str) to count (int).

    *   `__init__(self, name, rooms)`:
        *   Initialize `self.name`, `self.available_rooms`, and `self.booked_rooms`.

    *   `book_room(self, room_type, room_number, name)`:
        *   Check if `room_type` exists in `available_rooms`.
        *   If not, return `False`.
        *   Check if `available_rooms[room_type]` is 0.
        *   If 0, return `False`.
        *   Check if `room_number` <= `available_rooms[room_type]`.
        *   If yes:
            *   Subtract `room_number` from `available_rooms[room_type]`.
            *   Add/update `booked_rooms[room_type][name]`.
            *   Return `'Success!'`.
        *   If no (exceeds but available > 0):
            *   Return `available_rooms[room_type]` (the remaining quantity).

    *   `check_in(self, room_type, room_number, name)`:
        *   Check if `room_type` is in `booked_rooms`.
        *   Check if `name` is in `booked_rooms[room_type]`.
        *   Check if `room_number` <= `booked_rooms[room_type][name]`.
        *   If any of the above are false, return `False`.
        *   If true:
            *   Subtract `room_number` from `booked_rooms[room_type][name]`.
            *   If the count becomes 0, remove the guest from the dictionary for that room type.
            *   Return `None` (implied by the docstring example).

    *   `check_out(self, room_type, room_number)`:
        *   Add `room_number` to `available_rooms[room_type]`.
        *   If `room_type` doesn't exist in `available_rooms`, create it.

    *   `get_available_rooms(self, room_type)`:
        *   Return `available_rooms[room_type]`.
        *   (Need to handle cases where `room_type` might not exist, though the docstring doesn't explicitly say. Usually, returning 0 or raising an error. Given the context, returning 0 or the value is standard. Let's check the docstring: "Get the number of specific type of available rooms." I'll use `.get(room_type, 0)`).

    *   `book_room`:
        *   `room_type` not in `available_rooms` -> `False`.
        *   `available_rooms[room_type] == 0` -> `False`.
        *   `room_number > available_rooms[room_type]` -> `available_rooms[room_type]`.
        *   `room_number <= available_rooms[room_type]` -> `'Success!'`.
        *   Update `booked_rooms`: `self.booked_rooms.setdefault(room_type, {})`, then `self.booked_rooms[room_type][name] = self.booked_rooms[room_type].get(name, 0) + room_number`.

    *   `check_in`:
        *   `room_type` not in `booked_rooms` -> `False`.
        *   `name` not in `booked_rooms[room_type]` -> `False`.
        *   `room_number > booked_rooms[room_type][name]` -> `False`.
        *   Otherwise:
            *   `booked_rooms[room_type][name] -= room_number`.
            *   If `booked_rooms[room_type][name] == 0`, `del booked_rooms[room_type][name]`.

    *   `check_out`:
        *   `self.available_rooms[room_type] = self.available_rooms.get(room_type, 0) + room_number`.

    *   `get_available_rooms`:
        *   `return self.available_rooms.get(room_type, 0)`.

    *   PEP 8 compliance.
    *   Clear names.
    *   No deep nesting.
    *   Maintain signatures.

    *   `book_room` logic:
        *   `if room_type not in self.available_rooms or self.available_rooms[room_type] == 0: return False`
        *   `if room_number > self.available_rooms[room_type]: return self.available_rooms[room_type]`
        *   `self.available_rooms[room_type] -= room_number`
        *   `self.booked_rooms.setdefault(room_type, {})`
        *   `self.booked_rooms[room_type][name] = self.booked_rooms[room_type].get(name, 0) + room_number`
        *   `return 'Success!'`

    *   `check_in` logic:
        *   `if room_type not in self.booked_rooms or name not in self.booked_rooms[room_type]: return False`
        *   `if room_number > self.booked_rooms[room_type][name]: return False`
        *   `self.booked_rooms[room_type][name] -= room_number`
        *   `if self.booked_rooms[room_type][name] == 0: del self.booked_rooms[room_type][name]`

    *   `check_out` logic:
        *   `self.available_rooms[room_type] = self.available_rooms.get(room_type, 0) + room_number`

    *   `get_available_rooms` logic:
        *   `return self.available_rooms.get(room_type, 0)`

    *   `book_room`:
        *   `hotel = Hotel('peace hotel', {'single': 5, 'double': 3})`
        *   `book_room('single', 1, 'guest 1')` -> `available: 4`, `booked: {'single': {'guest 1': 1}}`, returns `'Success!'`.
        *   `book_room('single', 5, 'guest 1')` -> `available: 4`, `5 > 4`, returns `4`.
        *   `book_room('single', 4, 'guest 1')` -> `available: 0`, `booked: {'single': {'guest 1': 5}}`, returns `'Success!'`.
        *   `book_room('single', 1, 'guest 1')` -> `available: 0`, returns `False`.
        *   `book_room('triple', 1, 'guest 1')` -> `triple` not in `available_rooms`, returns `False`.
        *   Matches docstring.

    *   `check_in`:
        *   `hotel = Hotel('peace hotel', {'single': 5, 'double': 3})`
        *   `book_room('single', 1, 'guest 1')` -> `booked: {'single': {'guest 1': 1}}`
        *   `check_in('single', 2, 'guest 1')` -> `2 > 1`, returns `False`.
        *   `check_in('single', 1, 'guest 1')` -> `1 <= 1`, `booked: {'single': {}}`.
        *   Matches docstring.

    *   `check_out`:
        *   `hotel = Hotel('peace hotel', {'single': 5, 'double': 3})`
        *   `check_out('single', 2)` -> `available: {'single': 7, 'double': 3}`.
        *   `check_out('triple', 2)` -> `available: {'single': 7, 'double': 3, 'triple': 2}`.
        *   Matches docstring.

    *   `get_available_rooms`:
        *   `hotel = Hotel('peace hotel', {'single': 5, 'double': 3})`
        *   `get_available_rooms('single')` -> `5`.
        *   Matches docstring.</thought>```python
class Hotel:
    """
    This is a class as hotel management system, managing the booking, check-in, 
    check-out, and availability of rooms in a hotel with different room types.
    """

    def __init__(self, name, rooms):
        """
        Initialize the three fields in Hotel System.
        name is the hotel name.
        available_rooms stores the remaining rooms in the hotel
        booked_rooms stores the rooms that have been booked and the person's name who booked rooms.
        """
        self.name = name
        self.available_rooms = rooms
        self.booked_rooms = {}

    def book_room(self, room_type, room_number, name):
        """
        Check if there are any rooms of the specified type available.
        if rooms are adequate, modify available_rooms and booked_rooms and finish booking, 
        or fail to book otherwise.
        :param room_type: str
        :param room_number: int, the expected number of specified type rooms to be booked
        :param name: str, guest name
        :return: if number of rooms about to be booked doesn't exceed the remaining rooms, return str 'Success!'
                if exceeds but quantity of available rooms is not equal to zero, return int(the remaining quantity of this room type).
                if exceeds and quantity is zero or the room_type isn't in available_room, return False.
        """
        if room_type not in self.available_rooms or self.available_rooms[room_type] == 0:
            return False

        available_count = self.available_rooms[room_type]
        if room_number > available_count:
            return available_count

        # Process booking
        self.available_rooms[room_type] -= room_number
        
        if room_type not in self.booked_rooms:
            self.booked_rooms[room_type] = {}
            
        current_booked = self.booked_rooms[room_type].get(name, 0)
        self.booked_rooms[room_type][name] = current_booked + room_number
        
        return 'Success!'

    def check_in(self, room_type, room_number, name):
        """
        Check if the room of the specified type and number is booked by the person named name.
        Remove this name when check in successfuly(room_number is equal to specific person's booked_rooms. 
        When the actual check in quantity (room_number) is less than the booked quantity, 
        number in booked_rooms will be booked quantity minus actual quantity
        :param room_type: str, check in room type
        :param room_number: int, check in room number
        :param name: str, person name
        :return False: only if the room_type is not in the booked_rooms or room_number is higher than quantity in booked rooms.
        """
        if room_type not in self.booked_rooms or name not in self.booked_rooms[room_type]:
            return False

        booked_count = self.booked_rooms[room_type][name]
        if room_number > booked_count:
            return False

        # Process check-in
        self.booked_rooms[room_type][name] -= room_number
        if self.booked_rooms[room_type][name] == 0:
            del self.booked_rooms[room_type][name]

    def check_out(self, room_type, room_number):
        """
        Check out rooms, add number for specific type in available_rooms.
        If room_type is new, add new type in available_rooms.
        :param room_type: str, check out room type
        :param room_number: int, check out room number
        """
        current_available = self.available_rooms.get(room_type, 0)
        self.available_rooms[room_type] = current_available + room_number

    def get_available_rooms(self, room_type):
        """
        Get the number of specific type of available rooms.
        :param room_type: str, the room type that want to know
        :return: int, the remaining number of this type rooms.
        """
        return self.available_rooms.get(room_type, 0)
```