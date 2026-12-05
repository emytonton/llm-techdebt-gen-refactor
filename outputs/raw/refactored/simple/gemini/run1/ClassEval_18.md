```python
class CamelCaseMap:
    """
    A dictionary-like class that automatically converts snake_case keys into camelCase.
    """

    def __init__(self):
        """Initialize data to an empty dictionary."""
        self._data = {}

    def __getitem__(self, key):
        """Return the value corresponding to the key."""
        return self._data[self._convert_key(key)]

    def __setitem__(self, key, value):
        """Set the value corresponding to the key."""
        self._data[self._convert_key(key)] = value

    def __delitem__(self, key):
        """Delete the value corresponding to the key."""
        del self._data[self._convert_key(key)]

    def __iter__(self):
        """Return an iterator over the keys."""
        return iter(self._data)

    def __len__(self):
        """Return the number of items in the map."""
        return len(self._data)

    def _convert_key(self, key):
        """Convert a key string into camelCase."""
        return self._to_camel_case(key)

    @staticmethod
    def _to_camel_case(key):
        """Convert a key string into camelCase."""
        if not key:
            return key
        parts = key.split('_')
        return parts[0] + ''.join(word.capitalize() for word in parts[1:])
```