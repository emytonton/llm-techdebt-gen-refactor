class BookManagement:
    """
    A class for managing a book inventory system. 
    Supports adding, removing, viewing the inventory, and checking the quantity of specific books.
    """

    def __init__(self):
        """
        Initialize the inventory of Book Management.
        """
        self.inventory = {}

    def _sort_inventory(self):
        """
        Internal helper to keep the inventory dictionary sorted by book title.
        """
        self.inventory = dict(sorted(self.inventory.items()))

    def add_book(self, title, quantity=1):
        """
        Add one or several books to the inventory.
        :param title: str, the book title
        :param quantity: int, default value is 1.
        """
        self.inventory[title] = self.inventory.get(title, 0) + quantity
        self._sort_inventory()

    def remove_book(self, title, quantity):
        """
        Remove one or several books from the inventory.
        Raises ValueError if the book is not found or the quantity is insufficient.
        :param title: str, the book title
        :param quantity: int
        """
        current_quantity = self.inventory.get(title, 0)
        if current_quantity < quantity:
            raise ValueError("Invalid input: Book not found or insufficient quantity.")

        self.inventory[title] = current_quantity - quantity
        if self.inventory[title] == 0:
            del self.inventory[title]
            
        self._sort_inventory()

    def view_inventory(self):
        """
        Get the current inventory of the Book Management system.
        :return: dict, {title(str): quantity(int), ...}
        >>> bookManagement = BookManagement()
        >>> bookManagement.add_book("book1", 1)
        >>> bookManagement.add_book("book2", 1)
        >>> bookManagement.view_inventory()
        {'book1': 1, 'book2': 1}
        """
        return self.inventory

    def view_book_quantity(self, title):
        """
        Get the quantity of a specific book.
        :param title: str, the title of the book.
        :return: int, the quantity of the book. Returns 0 if the title does not exist.
        >>> bookManagement = BookManagement()
        >>> bookManagement.add_book("book1", 1)
        >>> bookManagement.view_book_quantity("book3")
        0
        """
        return self.inventory.get(title, 0)
