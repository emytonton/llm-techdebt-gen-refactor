```python
import urllib.parse
from typing import Dict


class URLHandler:
    """
    The class supports handling URLs, including extracting the scheme, host, path,
    query parameters, and fragment.
    """

    def __init__(self, url: str) -> None:
        """
        Initialize URLHandler with the given URL.

        :param url: The URL string to parse.
        """
        self._url = url
        self._parsed = urllib.parse.urlparse(url)
        # Cache computed values to avoid repeated work and keep methods simple.
        self._path_with_query_fragment = self._build_path_with_query_fragment()
        self._query_params = self._parse_query_params()

    def get_scheme(self) -> str:
        """
        Get the scheme of the URL.

        :return: The scheme component of the URL.
        >>> urlhandler = URLHandler("https://www.baidu.com/s?wd=aaa&rsv_spt=1#page")
        >>> urlhandler.get_scheme()
        "https"
        """
        return self._parsed.scheme

    def get_host(self) -> str:
        """
        Get the host domain name of the URL.

        :return: The netloc component of the URL.
        >>> urlhandler = URLHandler("https://www.baidu.com/s?wd=aaa&rsv_spt=1#page")
        >>> urlhandler.get_host()
        "www.baidu.com"
        """
        return self._parsed.netloc

    def get_path(self) -> str:
        """
        Get the resource path including query string and fragment.

        :return: The path component, optionally followed by '?query' and '#fragment'.
        >>> urlhandler = URLHandler("https://www.baidu.com/s?wd=aaa&rsv_spt=1#page")
        >>> urlhandler.get_path()
        "/s?wd=aaa&rsv_spt=1#page"
        """
        return self._path_with_query_fragment

    def get_query_params(self) -> Dict[str, str]:
        """
        Get the query parameters as a dictionary (first value for each key).

        :return: Dictionary mapping parameter names to their first value.
        >>> urlhandler = URLHandler("https://www.baidu.com/s?wd=aaa&rsv_spt=1#page")
        >>> urlhandler.get_query_params()
        {"wd": "aaa", "rsv_spt": "1"}
        """
        return self._query_params

    def get_fragment(self) -> str:
        """
        Get the fragment identifier of the URL.

        :return: The fragment component (after '#').
        >>> urlhandler = URLHandler("https://www.baidu.com/s?wd=aaa&rsv_spt=1#page")
        >>> urlhandler.get_fragment()
        "page"
        """
        return self._parsed.fragment

    # --------------------------------------------------------------------- #
    # Private helper methods
    # --------------------------------------------------------------------- #
    def _build_path_with_query_fragment(self) -> str:
        """
        Reconstruct the path component including query and fragment exactly as
        returned by the original implementation.
        """
        path = self._parsed.path
        if self._parsed.query:
            path += '?' + self._parsed.query
        if self._parsed.fragment:
            path += '#' + self._parsed.fragment
        return path

    def _parse_query_params(self) -> Dict[str, str]:
        """
        Parse the query string into a dict of single values (first occurrence).
        """
        query_dict = urllib.parse.parse_qs(self._parsed.query)
        return {key: values[0] for key, values in query_dict.items()}
```