```python
import urllib.parse


class UrlPath:
    """
    Utility class for encapsulating and manipulating the path component of a URL.
    Supports adding segments, parsing path strings, and building path strings with optional encoding.
    """

    def __init__(self):
        """Initializes the UrlPath object with an empty list of segments."""
        self.segments = []

    def add(self, segment):
        """
        Adds a segment to the list of segments in the UrlPath.

        :param segment: str, the segment to add.
        >>> url_path = UrlPath()
        >>> url_path.add('foo')
        >>> url_path.add('bar')
        >>> url_path.segments
        ['foo', 'bar']
        """
        self.segments.append(segment)

    def parse(self, path, charset):
        """
        Parses a given path string and populates the list of segments in the UrlPath.

        :param path: str, the path string to parse.
        :param charset: str, the character encoding of the path string.
        >>> url_path = UrlPath()
        >>> url_path.parse('/foo/bar/', 'utf-8')
        >>> url_path.segments
        ['foo', 'bar']
        """
        fixed_path = self.fix_path(path)
        parts = fixed_path.split('/')
        self.segments = [
            urllib.parse.unquote(part, encoding=charset)
            for part in parts
            if part
        ]

    @staticmethod
    def fix_path(path):
        """
        Fixes the given path string by removing leading and trailing slashes.

        :param path: str, the path string to fix.
        :return: str, the fixed path string.
        >>> UrlPath.fix_path('/foo/bar/')
        'foo/bar'
        """
        return path.strip('/')
```