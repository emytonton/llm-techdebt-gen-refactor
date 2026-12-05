<thought>*   Class Name: `PageUtil`
    *   Purpose: Pagination and search utility.
    *   Methods to implement: `__init__`, `get_page`, `get_page_info`, `search`.

    *   `__init__(self, data, page_size)`:
        *   `data`: list of items.
        *   `page_size`: items per page.
        *   `total_items`: length of data.
        *   `total_pages`: calculated as `(total_items + page_size - 1) // page_size`.

    *   `get_page(self, page_number)`:
        *   Input: `page_number` (1-indexed based on the docstring example `get_page(1)` returning `[1]` for data `[1, 2, 3, 4]` and size `1`).
        *   Logic:
            *   Start index: `(page_number - 1) * self.page_size`
            *   End index: `page_number * self.page_size`
            *   Return slice of `self.data`.
        *   Edge cases: If `page_number` is out of bounds, it should probably return an empty list or handle it gracefully. The docstring doesn't specify, but standard slicing in Python handles out-of-bounds indices by returning what's available.

    *   `get_page_info(self, page_number)`:
        *   Input: `page_number`.
        *   Output: Dictionary with:
            *   `current_page`: `page_number`
            *   `per_page`: `self.page_size`
            *   `total_pages`: `self.total_pages`
            *   `total_items`: `self.total_items`
            *   `has_previous`: `True` if `page_number > 1`, else `False`.
            *   `has_next`: `True` if `page_number < self.total_pages`, else `False`.
            *   `data`: result of `self.get_page(page_number)`.

    *   `search(self, keyword)`:
        *   Input: `keyword` (string).
        *   Logic:
            *   Filter `self.data` for items that "contain" the keyword.
            *   Since `data` can contain integers (based on examples), I should convert items to strings before checking if the keyword is in them.
            *   `results = [item for item in self.data if keyword in str(item)]`
            *   `total_results = len(results)`
            *   `total_pages = (total_results + self.page_size - 1) // self.page_size` (Wait, the docstring example for `search` shows `total_pages: 1` for 1 result and `page_size: 1`. This matches the formula).
        *   Output: Dictionary with:
            *   `keyword`: `keyword`
            *   `total_results`: `total_results`
            *   `total_pages`: `total_pages`
            *   `results`: `results`

    *   `get_page(1)` for `[1, 2, 3, 4]` and `page_size=1` -> `[1]`. Correct.
    *   `get_page_info(1)` for `[1, 2, 3, 4]` and `page_size=1` -> `current_page: 1, per_page: 1, total_pages: 4, total_items: 4, has_previous: False, has_next: True, data: [1]`. Correct.
    *   `search("1")` for `[1, 2, 3, 4]` and `page_size=1` -> `keyword: "1", total_results: 1, total_pages: 1, results: [1]`. Correct.

    *   Ensure the class structure is exactly as requested.
    *   No extra imports needed unless `math` is used for ceiling, but `(a + b - 1) // b` is the standard integer way.

    *   `get_page`: `start = (page_number - 1) * self.page_size`, `end = start + self.page_size`.
    *   `get_page_info`: Use `get_page` method.
    *   `search`: Use list comprehension with `str(item)`.</thought>```python
class PageUtil:
    """
    PageUtil class is a versatile utility for handling pagination and search functionalities in an efficient and convenient manner.
    """

    def __init__(self, data, page_size):
        """
        Initialize the PageUtil object with the given data and page size.
        :param data: list, the data to be paginated
        :param page_size: int, the number of items per page
        """
        self.data = data
        self.page_size = page_size
        self.total_items = len(data)
        self.total_pages = (self.total_items + page_size - 1) // page_size if page_size > 0 else 0

    def get_page(self, page_number):
        """
        Retrieve a specific page of data.
        :param page_number: int, the page number to fetch
        :return: list, the data on the specified page
        >>> page_util = PageUtil([1, 2, 3, 4], 1)
        >>> page_util.get_page(1)
        [1]
        """
        if page_number < 1 or page_number > self.total_pages:
            return []
        
        start_index = (page_number - 1) * self.page_size
        end_index = start_index + self.page_size
        return self.data[start_index:end_index]

    def get_page_info(self, page_number):
        """
        Retrieve information about a specific page.
        :param page_number: int, the page number to fetch information about
        :return: dict, containing page information such as current page number, total pages, etc.
        >>> page_util = PageUtil([1, 2, 3, 4], 1)
        >>> page_util.get_page_info(1)
        >>> {
        >>>     "current_page": 1,
        >>>     "per_page": 1,
        >>>     "total_pages": 4,
        >>>     "total_items": 4,
        >>>     "has_previous": False,
        >>>     "has_next": True,
        >>>     "data": [1]
        >>> }
        """
        return {
            "current_page": page_number,
            "per_page": self.page_size,
            "total_pages": self.total_pages,
            "total_items": self.total_items,
            "has_previous": page_number > 1,
            "has_next": page_number < self.total_pages,
            "data": self.get_page(page_number)
        }

    def search(self, keyword):
        """
        Search for items in the data that contain the given keyword.
        :param keyword: str, the keyword to search for
        :return: dict, containing search information such as total results and matching items
        >>> page_util = PageUtil([1, 2, 3, 4], 1)
        >>> page_util.search("1")
        >>> search_info = {
        >>>     "keyword": "1",
        >>>     "total_results": 1,
        >>>     "total_pages": 1,
        >>>     "results": [1]
        >>> }
        """
        results = [item for item in self.data if keyword in str(item)]
        total_results = len(results)
        total_pages = (total_results + self.page_size - 1) // self.page_size if self.page_size > 0 else 0
        
        return {
            "keyword": keyword,
            "total_results": total_results,
            "total_pages": total_pages,
            "results": results
        }
```