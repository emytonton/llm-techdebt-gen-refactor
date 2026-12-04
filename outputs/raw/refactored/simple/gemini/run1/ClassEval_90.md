```python
from urllib.parse import parse_qs, urlparse


class URLHandler:
    """Handles URLs, including extracting the scheme, host, path, query parameters, and fragment."""

    def __init__(self, url):
        """Initialize URLHandler with a URL."""
        self.url = url
        self._parsed_url = urlparse(url)

    def get_scheme(self):
        """Get the scheme of the URL.

        >>> urlhandler = URLHandler("https://www.baidu.com/s?wd=aaa&rsv_spt=1#page")
        >>> urlhandler.get_scheme()
        "https"
        """
        return self._parsed_url.scheme

    def get_host(self):
        """Get the host domain name of the URL.

        >>> urlhandler = URLHandler("https://www.baidu.com/s?wd=aaa&rsv_spt=1#page")
        >>> urlhandler.get_host()
        "www.baidu.com"
        """
        return self._parsed_url.hostname

    def get_path(self):
        """Get the resource address of the URL, including query and fragment as per legacy behavior.

        >>> urlhandler = URLHandler("https://www.baidu.com/s?wd=aaa&rsv_spt=1#page")
        >>> urlhandler.get_path()
        "/s?wd=aaa&rsv_spt=1#page"
        """
        path = self._parsed_url.path
        if query := self._parsed_url.query:
            path = f"{path}?{query}"
        if fragment := self._parsed_url.fragment:
            path = f"{path}#{fragment}"
        return path

    def get_query_params(self):
        """Get the request parameters of the URL as a dictionary.

        >>> urlhandler = URLHandler("https://www.baidu.com/s?wd=aaa&rsv_spt=1#page")
        >>> urlhandler.get_query_params()
        {"wd": "aaa", "rsv_spt": "1"}
        """
        return {
            k: v[0] if len(v) == 1 else v
            for k, v in parse_qs(self._parsed_url.query).items()
        }

    def get_fragment(self):
        """Get the fragment after '#' in the URL.

        >>> urlhandler = URLHandler("https://www.baidu.com/s?wd=aaa&rsv_spt=1#page")
        >>> urlhandler.get_fragment()
        "page"
        """
        return self._parsed_url.fragment
```