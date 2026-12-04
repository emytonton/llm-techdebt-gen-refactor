```python
import numpy as np
from typing import List, Tuple, Union


class MetricsCalculator2:
    """
    The class provides methods to calculate Mean Reciprocal Rank (MRR) and Mean Average Precision (MAP)
    based on input data. MRR measures the ranking quality and MAP measures the average precision.
    """

    def __init__(self):
        pass

    @staticmethod
    def _reciprocal_rank(results: List[int]) -> float:
        """Compute reciprocal rank for a single result list."""
        for idx, val in enumerate(results):
            if val == 1:
                return 1.0 / (idx + 1)
        return 0.0

    @staticmethod
    def _average_precision(results: List[int], total_relevant: int) -> float:
        """Compute average precision for a single result list given total relevant items."""
        if total_relevant == 0:
            return 0.0
        precisions = []
        relevant_count = 0
        for idx, val in enumerate(results):
            if val == 1:
                relevant_count += 1
                precisions.append(relevant_count / (idx + 1))
        return sum(precisions) / total_relevant

    @staticmethod
    def mrr(data: Union[Tuple[List[int], int], List[Tuple[List[int], int]]]) -> Tuple[float, List[float]]:
        """
        Compute the MRR of the input data. MRR is the mean of reciprocal rank.
        :param data: A tuple (results, ground_truth_num) or a list of such tuples.
                     results: list of 0/1 where 1 indicates a correct answer.
                     ground_truth_num: total number of ground truth items (unused for MRR).
        :return: A tuple (mean_reciprocal_rank, list_of_reciprocal_ranks).
        """
        if isinstance(data, tuple):
            # Single query
            results, _ = data
            rr = MetricsCalculator2._reciprocal_rank(results)
            return rr, [rr]
        elif isinstance(data, list):
            # Multiple queries
            reciprocal_ranks = [MetricsCalculator2._reciprocal_rank(results) for results, _ in data]
            mean_rr = float(np.mean(reciprocal_ranks)) if reciprocal_ranks else 0.0
            return mean_rr, reciprocal_ranks
        else:
            raise TypeError("Input data must be a tuple or a list of tuples.")

    @staticmethod
    def map(data: Union[Tuple[List[int], int], List[Tuple[List[int], int]]]) -> Tuple[float, List[float]]:
        """
        Compute the MAP of the input data. MAP is the mean of average precision.
        :param data: A tuple (results, ground_truth_num) or a list of such tuples.
                     results: list of 0/1 where 1 indicates a correct answer.
                     ground_truth_num: total number of ground truth items (used as denominator for AP).
        :return: A tuple (mean_average_precision, list_of_average_precisions).
        """
        if isinstance(data, tuple):
            # Single query
            results, total_relevant = data
            ap = MetricsCalculator2._average_precision(results, total_relevant)
            return ap, [ap]
        elif isinstance(data, list):
            # Multiple queries
            average_precisions = [
                MetricsCalculator2._average_precision(results, total_relevant)
                for results, total_relevant in data
            ]
            mean_ap = float(np.mean(average_precisions)) if average_precisions else 0.0
            return mean_ap, average_precisions
        else:
            raise TypeError("Input data must be a tuple or a list of tuples.")
```