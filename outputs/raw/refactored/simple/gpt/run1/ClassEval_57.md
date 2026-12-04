```python
import numpy as np
from typing import List, Tuple, Union, Callable


class MetricsCalculator2:
    """
    The class provides methods to calculate Mean Reciprocal Rank (MRR) and Mean Average Precision (MAP)
    based on input data. MRR measures ranking quality, while MAP measures average precision.
    """

    def __init__(self):
        pass

    @staticmethod
    def _reciprocal_rank(results: List[int], _: int) -> float:
        """Compute reciprocal rank for a single query."""
        for idx, val in enumerate(results):
            if val == 1:
                return 1.0 / (idx + 1)
        return 0.0

    @staticmethod
    def _average_precision(results: List[int], ground_truth_num: int) -> float:
        """Compute average precision for a single query."""
        if ground_truth_num == 0:
            return 0.0
        relevant_count = 0
        sum_precision = 0.0
        for idx, val in enumerate(results):
            if val == 1:
                relevant_count += 1
                precision_at_k = relevant_count / (idx + 1)
                sum_precision += precision_at_k
        return sum_precision / ground_truth_num

    @staticmethod
    def _compute_metric(
        data: Union[Tuple[List[int], int], List[Tuple[List[int], int]]],
        metric_fn: Callable[[List[int], int], float]
    ) -> Tuple[float, List[float]]:
        """
        Compute metric for single query or multiple queries.
        
        Args:
            data: Either a single tuple (results, ground_truth_num) or a list of such tuples.
            metric_fn: Function to compute metric for a single query.
            
        Returns:
            Tuple of (average_metric, list_of_metrics_per_query).
        """
        if isinstance(data, tuple):
            # Single query
            metric = metric_fn(data[0], data[1])
            return metric, [metric]
        elif isinstance(data, list):
            # Multiple queries
            metrics = [metric_fn(results, gt) for results, gt in data]
            avg_metric = np.mean(metrics) if metrics else 0.0
            return avg_metric, metrics
        else:
            raise TypeError("Input data must be a tuple or a list of tuples.")

    @staticmethod
    def mrr(data):
        """
        Compute the MRR of the input data. MRR is a widely used evaluation index. It is the mean of reciprocal rank.
        :param data: the data must be a tuple, list 0,1,eg.([1,0,...],5).  In each tuple (actual result,ground truth num),ground truth num is the total ground num.
         ([1,0,...],5),
        or list of tuple eg. [([1,0,1,...],5),([1,0,...],6),([0,0,...],5)].
        1 stands for a correct answer, 0 stands for a wrong answer.
        :return: if input data is list, return the recall of this list. if the input data is list of list, return the
        average recall on all list. The second return value is a list of precision for each input.
        >>> MetricsCalculator2.mrr(([1, 0, 1, 0], 4))
        >>> MetricsCalculator2.mrr([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])
        1.0, [1.0]
        0.75, [1.0, 0.5]
        """
        return MetricsCalculator2._compute_metric(data, MetricsCalculator2._reciprocal_rank)

    @staticmethod
    def map(data):
        """
        Compute the MAP of the input data. MAP is a widely used evaluation index. It is the mean of AP (average precision).
        :param data: the data must be a tuple, list 0,1,eg.([1,0,...],5).  In each tuple (actual result,ground truth num),ground truth num is the total ground num.
         ([1,0,...],5),
        or list of tuple eg. [([1,0,1,...],5),([1,0,...],6),([0,0,...],5)].
        1 stands for a correct answer, 0 stands for a wrong answer.
        :return: if input data is list, return the recall of this list. if the input data is list of list, return the
        average recall on all list. The second return value is a list of precision for each input.
        >>> MetricsCalculator2.map(([1, 0, 1, 0], 4))
        >>> MetricsCalculator2.map([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])
        0.41666666666666663, [0.41666666666666663]
        0.3333333333333333, [0.41666666666666663, 0.25]
        """
        return MetricsCalculator2._compute_metric(data, MetricsCalculator2._average_precision)
```