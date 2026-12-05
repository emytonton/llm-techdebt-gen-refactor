import math
import itertools
from typing import List

class CombinationCalculator:
    """
    A class to calculate the number of combinations and generate all possible 
    combinations from a provided list of data.
    """

    def __init__(self, datas: List[str]):
        """
        Initialize the calculator with a list of data.
        """
        self.datas = datas

    @staticmethod
    def count(n: int, m: int) -> int:
        """
        Calculate the number of combinations for a specific count.
        :param n: The total number of elements.
        :param m: The number of elements in each combination.
        :return: The number of combinations.
        >>> CombinationCalculator.count(4, 2)
        6
        """
        return math.comb(n, m)

    @staticmethod
    def count_all(n: int) -> int:
        """
        Calculate the number of all possible combinations.
        :param n: The total number of elements.
        :return: The number of all possible combinations. 
                 Returns float("inf") if the result exceeds 2^63-1.
        >>> CombinationCalculator.count_all(4)
        15
        """
        total_combinations = (2**n) - 1
        if total_combinations > (2**63 - 1):
            return float("inf")
        return total_combinations

    def select(self, m: int) -> List[List[str]]:
        """
        Generate combinations with a specified number of elements.
        :param m: The number of elements in each combination.
        :return: A list of combinations.
        >>> calc = CombinationCalculator(["A", "B", "C", "D"])
        >>> calc.select(2)
        [['A', 'B'], ['A', 'C'], ['A', 'D'], ['B', 'C'], ['B', 'D'], ['C', 'D']]
        """
        # Use itertools.combinations for optimal performance and readability
        return [list(combo) for combo in itertools.combinations(self.datas, m)]

    def select_all(self) -> List[List[str]]:
        """
        Generate all possible combinations of selecting elements from the given data list.
        :return: A list of combinations.
        >>> calc = CombinationCalculator(["A", "B", "C", "D"])
        >>> calc.select_all()
        [['A'], ['B'], ['C'], ['D'], ['A', 'B'], ['A', 'C'], ['A', 'D'], ['B', 'C'], ['B', 'D'], ['C', 'D'], ['A', 'B', 'C'], ['A', 'B', 'D'], ['A', 'C', 'D'], ['B', 'C', 'D'], ['A', 'B', 'C', 'D']]
        """
        all_combinations = []
        for m in range(1, len(self.datas) + 1):
            all_combinations.extend(self.select(m))
        return all_combinations

    def _select(self, dataIndex: int, resultList: List[str], resultIndex: int, result: List[List[str]]):
        """
        Generate combinations with a specified number of elements by recursion.
        Maintained for internal compatibility, though select() now uses itertools.
        """
        if resultIndex == len(resultList):
            result.append(list(resultList))
            return

        for i in range(dataIndex, len(self.datas)):
            resultList[resultIndex] = self.datas[i]
            self._select(i + 1, resultList, resultIndex + 1, result)
