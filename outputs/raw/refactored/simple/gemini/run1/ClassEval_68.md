```python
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
        self.total_pages = self._calculate_total_pages(self.total_items)

    def _calculate_total_pages(self, total_items):
        """Helper method to calculate total pages safely avoiding division/modulo issues."""
        if self.page_size <= 0:
            return 0
        return (total_items + self.page_size - 1) // self.page_size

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
        """
        current_page = max(1, min(page_number, self.total_pages)) if self.total_pages > 0 else 1
        
        return {
            "current_page": current_page,
            "per_page": self.page_size,
            "total_pages": self.total_pages,
            "total_items": self.total_items,
            "has_previous": current_page > 1,
            "has_next": current_page < self.total_pages,
            "data": self.get_page(current_page)
        }

    def search(self, keyword):
        """
        Search for items in the data that contain the given keyword.
        :param keyword: str, the keyword to search for
        :return: dict, containing search information such as total results and matching items
        """
        keyword_str = str(keyword)
        matching_items = [
            item for item in self.data 
            if keyword_str in str(item)
        ]
        total_results = len(matching_items)

        return {
            "keyword": keyword,
            "total_results": total_results,
            "total_pages": self._calculate_total_pages(total_results),
            "results": matching_items
        }
```