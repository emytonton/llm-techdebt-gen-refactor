```python
class CamelCaseMap:
    """
    A dictionary-like class that automatically converts snake_case keys to camelCase.

    This allows using snake_case notation for keys while internally storing them
    in camelCase format.
    """

    def __init__(self):
        """Initialize an empty internal data store."""
        self._data = {}

    def __getitem__(self, key):
        """
        Return the value corresponding to the key.

        :param key: The key in snake_case.
        :return: The value associated with the camelCase version of the key.
        >>> camel_map = CamelCaseMap()
        >>> camel_map['first_name'] = 'John'
        >>> camel_map['first_name']
        'John'
        """
        camel_key = self._convert_key(key)
        return self._data[camel_key]

    def __setitem__(self, key, value):
        """
        Set the value for the given key.

        :param key: The key in snake_case.
        :param value: The value to store.
        >>> camel_map = CamelCaseMap()
        >>> camel_map['first_name'] = 'John'
        >>> camel_map['first_name']
        'John'
        """
        camel_key = self._convert_key(key)
        self._data[camel_key] = value

    def __delitem__(self, key):
        """
        Delete the item with the given key.

        :param key: The key in snake_case.
        >>> camel_map = CamelCaseMap()
        >>> camel_map['first_name'] = 'John'
        >>> del camel_map['first_name']
        >>> 'first_name' in camel_map
        False
        """
        camel_key = self._convert_key(key)
        del self._data[camel_key]

    def __iter__(self):
        """
        Return an iterator over the keys (in camelCase).

        :return: An iterator over the internal dictionary's keys.
        >>> camel_map = CamelCaseMap()
        >>> camel_map['first_name'] = 'John'
        >>> camel_map['last_name'] = 'Doe'
        >>> list(camel_map)
        ['firstName', 'lastName']
        """
        return iter(self._data)

    def __len__(self):
        """
        Return the number of items in the map.

        :return: The number of stored key-value pairs.
        >>> camel_map = CamelCaseMap()
        >>> camel_map['first_name'] = 'John'
        >>> camel_map['last_name'] = 'Doe'
        >>> len(camel_map)
        2
        """
        return len(self._data)

    def _convert_key(self, key):
        """
        Convert a snake_case key to camelCase.

        :param key: The key string to convert.
        :return: The key in camelCase.
        >>> camel_map = CamelCaseMap()
        >>> camel_map._convert_key('first_name')
        'firstName'
        """
        return self._to_camel_case(key)

    @staticmethod
    def _to_camel_case(key):
        """
        Convert a snake_case string to camelCase.

        :param key: The string to convert.
        :return: The camelCase version of the string.
        >>> CamelCaseMap._to_camel_case('first_name')
        'firstName'
        >>> CamelCaseMap._to_camel_case('single')
        'single'
        >>> CamelCaseMap._to_camel_case('')
        ''
        """
        parts = key.split('_')
        if not parts:
            return key
        return parts[0] + ''.join(part.capitalize() for part in parts[1:])
```