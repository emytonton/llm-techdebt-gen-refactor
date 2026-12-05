import urllib.parse

class UrlPath:
    """
    A utility class for encapsulating and manipulating the path component of a URL,
    providing functionality to add segments, parse path strings, and build paths.
    """

    def __init__(self):
        """
        Initializes the UrlPath object with an empty list of segments 
        and a flag indicating the presence of a trailing slash.
        """
        self.segments = []
        self.with_end_tag = False

    def add(self, segment):
        """
        Adds a segment to the list of segments in the UrlPath.
        
        :param segment: str, the segment to add.
        """
        self.segments.append(segment)

    def parse(self, path, charset):
        """
        Parses a given path string and populates the segments and end tag flag.
        
        :param path: str, the path string to parse.
        :param charset: str, the character encoding of the path string.
        """
        if not path:
            self.segments = []
            self.with_end_tag = False
            return

        # Determine if the path ends with a slash before decoding/stripping
        self.with_end_tag = path.endswith('/')
        
        # Decode the URL path and remove leading/trailing slashes
        unquoted_path = urllib.parse.unquote(path, encoding=charset)
        fixed_path = self.fix_path(unquoted_path)
        
        # Split into segments if the path is not empty
        self.segments = fixed_path.split('/') if fixed_path else []

    @staticmethod
    def fix_path(path):
        """
        Removes leading and trailing slashes from the given path string.
        
        :param path: str, the path string to fix.
        :return: str, the fixed path string.
        """
        return path.strip('/')
