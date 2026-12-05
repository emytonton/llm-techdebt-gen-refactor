class CamelCaseMap:
    """
    A dictionary-like class that allows keys to be provided in underscore_style 
    and automatically converts them to camelCase for internal storage.
    """

    def __init__(self):
        """Initialize the map with an empty dictionary."""
        self._data = {}

    def __getitem__(self, key):
        """
        Return the value corresponding to the key.
        
        >>> camelize_map = CamelCaseMap()
        >>> camelize_map['first_name'] = 'John'
        >>> camelize_map['first_name']
        'John'
        """
        return self._data[self._to_camel_case(key)]

    def __setitem__(self, key, value):
        """
        Set the value corresponding to the key.
        
        >>> camelize_map = CamelCaseMap()
        >>> camelize_map['first_name'] = 'John'
        >>> camelize_map['first_name'] = 'Jane'
        >>> camelize_map['first_name']
        'Jane'
        """
        self._data[self._to_camel_case(key)] = value

    def __delitem__(self, key):
        """
        Delete the value corresponding to the key.
        
        >>> camelize_map = CamelCaseMap()
        >>> camelize_map['first_name'] = 'John'
        >>> del camelize_map['first_name']
        >>> 'first_name' in camelize_map
        False
        """
        del self._data[self._to_camel_case(key)]

    def __iter__(self):
        """
        Return an iterator over the stored camelCase keys.
        
        >>> camelize_map = CamelCaseMap()
        >>> camelize_map['first_name'] = 'John'
        >>> list(camelize_map)
        ['firstName']
        """
        return iter(self._data)

    def __len__(self):
        """
        Return the number of items in the map.
        
        >>> camelize_map = CamelCaseMap()
        >>> camelize_map['first_name'] = 'John'
        >>> camelize_map['last_name'] = 'Doe'
        >>> len(camelize_map)
        2
        """
        return len(self._data)

    def _convert_key(self, key):
        """
        Internal wrapper to convert a key string into camel case.
        
        >>> CamelCaseMap()._convert_key('first_name')
        'firstName'
        """
        return self._to_camel_case(key)

    @staticmethod
    def _to_camel_case(key):
        """
        Convert a snake_case string into camelCase.
        
        >>> CamelCaseMap._to_camel_case('first_name')
        'firstName'
        """
        if not key:
            return key
        
        parts = key.split('_')
        # The first part remains as is, subsequent parts are capitalized
        return parts[0] + ''.join(word.capitalize() for word in parts[1:])
