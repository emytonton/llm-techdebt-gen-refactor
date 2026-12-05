class AvgPartition:
    """
    This is a class that partitions the given list into different blocks by specifying 
    the number of partitions, with each block having a uniformly distributed length.
    """

    def __init__(self, lst, limit):
        """
        Initialize the class with the given list and the number of partitions, 
        and check if the number of partitions is greater than 0.
        """
        if limit <= 0:
            raise ValueError("The number of partitions must be greater than 0.")
        
        self.lst = lst
        self.limit = limit
        # Pre-calculate size and remainder to avoid redundant calculations in get() and setNum()
        self._size, self._remainder = divmod(len(lst), limit)

    def setNum(self):
        """
        Calculate the size of each block and the remainder of the division.
        :return: the size of each block and the remainder of the division, tuple.
        >>> a = AvgPartition([1, 2, 3, 4], 2)
        >>> a.setNum()
        (2, 0)
        """
        return self._size, self._remainder

    def get(self, index):
        """
        Calculate the corresponding start and end positions based on the index 
        of the partition and return the corresponding block.
        :param index: the index of the partition, int.
        :return: the corresponding block, list.
        >>> a = AvgPartition([1, 2, 3, 4], 2)
        >>> a.get(0)
        [1, 2]
        """
        size, remainder = self.setNum()
        
        # The first 'remainder' blocks have size 'size + 1', others have size 'size'
        if index < remainder:
            start = index * (size + 1)
            end = start + size + 1
        else:
            # Offset by the extra elements distributed to the first 'remainder' blocks
            start = index * size + remainder
            end = start + size
            
        return self.lst[start:end]
