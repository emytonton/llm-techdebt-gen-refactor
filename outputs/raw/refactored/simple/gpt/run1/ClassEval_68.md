```python
from typing import Any, List, Dict, Union


class PageUtil:
    """
    PageUtil class is a versatile utility for handling pagination and search functionalities
    in an efficient and convenient manner.
    """

    def __init__(self, data: List[Any], page_size: int) -> None:
        """
        Initialize the PageUtil object with the given data and page size.

        :param data: List of items to be paginated
        :param page_size: Number of items per page (must be positive)
        :raises ValueError: If page_size is not positive
        """
        if page_size <= 0:
            raise ValueError("page_size must be a positive integer")

        self._data = data
        self._page_size = page_size
        self._total_items = len(data)
        self._total_pages = self._calculate_total_pages(self._total_items)

    @staticmethod
    def _calculate_total_pages(total_items: int, page_size: int) -> int:
        """Calculate total pages needed for given item count and page size."""
        return (total_items + page_size - 1) // page_size

    def _get_page_slice(self, page_number: int) -> List[Any]:
        """
        Get data slice for a specific page number.

        :param page_number: 1-based page number
        :return: List of items for the page, empty list if page_number is invalid
        """
        if page_number < 1 or page_number > self._total_pages:
            return []

        start = (page_number - 1) * self._page_size
        end = start + self._page_size
        return self._data[start:end]

    def get_page(self, page_number: int) -> List[Any]:
        """
        Retrieve a specific page of data.

        :param page_number: The page number to fetch (1-based)
        :return: List of items on the specified page
        >>> page_util = PageUtil([1, 2, 3, 4], 1)
        >>> page_util.get_page(1)
        [1]
        """
        return self._get_page_slice(page_number)

    def get_page_info(self, page_number: int) -> Dict[str, Union[int, bool, List[Any]]]:
        """
        Retrieve information about a specific page.

        :param page_number: The page number to fetch information about
        :return: Dictionary containing page metadata and data
        >>> page_util = PageUtil([1, 2, 3, 4], 1)
        >>> page_util.get_page_info(1)
        {
            "current_page": 1,
            "per_page": 1,
            "total_pages": 4,
            "total_items": 4,
            "has_previous": False,
            "has_next": True,
            "data": [1]
        }
        """
        data = self.get_page(page_number)
        has_previous = page_number > 1
        has_next = page_number < self._total_pages

        return {
            "current_page": page_number,
            "per_page": self._page_size,
            "total_pages": self._total_pages,
            "total_items": self._total_items,
            "has_previous": has_previous,
            "has_next": has_next,
            "data": data
        }

    def search(self, keyword: str) -> Dict[str, Union[str, int, List[Any]]]:
        """
        Search for items in the data that contain the given keyword.

        :param keyword: The keyword to search for (converted to string)
        :return: Dictionary containing search results and metadata
        >>> page_util = PageUtil([1, 2, 3, 4], 1)
        >>> page_util.search("1")
        {
            "keyword": "1",
            "total_results": 1,
            "total_pages": 1,
            "results": [1]
        }
        """
        keyword_str = str(keyword)
        results = [item for item in self._data if keyword_str in str(item)]
        total_results = len(results)
        total_pages = self._calculate_total_pages(total_results, self._page_size)

        return {
            "keyword": keyword,
            "total_results": total_results,
            "total_pages": total_pages,
            "results": results
        }
```