<thought>*   Class: `PageUtil`
    *   Purpose: Pagination and search utility.
    *   Methods to implement: `__init__`, `get_page`, `get_page_info`, `search`.
    *   Constraints: Follow PEP 8, maintainable code, no deep nesting, no unused variables, keep signatures unchanged.

    *   `__init__(self, data, page_size)`:
        *   `data`: list of items.
        *   `page_size`: items per page.
        *   Calculates `total_items` and `total_pages`.
        *   *Note:* The provided snippet already has the implementation for `__init__`. I should keep it or refine it if needed, but it looks correct.

    *   `get_page(self, page_number)`:
        *   Input: `page_number` (1-indexed based on the docstring example `get_page(1)` returning `[1]` for `page_size=1`).
        *   Logic: Calculate start and end indices.
        *   Start index: `(page_number - 1) * self.page_size`.
        *   End index: `page_number * self.page_size`.
        *   Handle edge cases: `page_number` out of bounds? Usually, pagination returns an empty list or clips. The docstring doesn't specify, but standard behavior is to return the slice.

    *   `get_page_info(self, page_number)`:
        *   Input: `page_number`.
        *   Output: Dictionary with `current_page`, `per_page`, `total_pages`, `total_items`, `has_previous`, `has_next`, and `data`.
        *   `has_previous`: `page_number > 1`.
        *   `has_next`: `page_number < self.total_pages`.
        *   `data`: Result of `get_page(page_number)`.

    *   `search(self, keyword)`:
        *   Input: `keyword` (string).
        *   Logic: Filter `self.data` for items containing the keyword.
        *   Since `self.data` can contain non-string items (e.g., integers in the example), I should convert items to strings before checking for the keyword.
        *   Output: Dictionary with `keyword`, `total_results`, `total_pages` (for the search results, though the docstring doesn't specify if search results are paginated, the example shows `total_pages: 1` and `results: [1]`, implying it returns all matching results but calculates how many pages they *would* take based on `self.page_size`).
        *   Wait, looking at the example: `page_util.search("1")` returns `total_pages: 1` and `results: [1]`. This suggests the search results are not paginated in the return value, but the metadata includes the page count.

    *   `get_page(1)` for `[1, 2, 3, 4]` with `page_size=1` returns `[1]`.
    *   `get_page_info(1)` returns `has_previous: False`, `has_next: True`.
    *   `search("1")` returns `total_results: 1`, `total_pages: 1`, `results: [1]`.

    *   `get_page`:
        ```python
        start = (page_number - 1) * self.page_size
        end = start + self.page_size
        return self.data[start:end]
        ```
    *   `get_page_info`:
        ```python
        return {
            "current_page": page_number,
            "per_page": self.page_size,
            "total_pages": self.total_pages,
            "total_items": self.total_items,
            "has_previous": page_number > 1,
            "has_next": page_number < self.total_pages,
            "data": self.get_page(page_number)
        }
        ```
    *   `search`:
        ```python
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

    *   PEP 8: Use 4 spaces, clear naming.
    *   Maintainability: Methods are short.
    *   Edge cases: `page_size` being 0 (though usually assumed positive), `page_number` being out of range.
    *   The `__init__` provided in the prompt is:
        ```python
        self.total_pages = (self.total_items + page_size - 1) // page_size
        ```
        This is a standard way to calculate ceiling division.

    *   `get_page(1)` -> `(1-1)*1` to `1*1` -> `[0:1]` -> `[1]`. Correct.
    *   `get_page_info(1)` -> `has_previous: 1 > 1` (False), `has_next: 1 < 4` (True). Correct.
    *   `search("1")` -> `str(1)` contains `"1"` -> `[1]`. `total_results: 1`. `total_pages: (1+1-1)//1 = 1`. Correct.</thought>```python
import math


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
        if page_number < 1 or self.page_size <= 0:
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
        
        # Calculate total pages for the search results based on the instance's page_size
        search_total_pages = 0
        if self.page_size > 0:
            search_total_pages = (total_results + self.page_size - 1) // self.page_size

        return {
            "keyword": keyword,
            "total_results": total_results,
            "total_pages": search_total_pages,
            "results": results
        }
```