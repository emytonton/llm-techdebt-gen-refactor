<thought>*   Class: `MetricsCalculator2`
    *   Methods: `mrr(data)` and `map(data)`.
    *   Input `data`: Either a single tuple `(results, gt_num)` or a list of such tuples.
    *   `results`: A list of 0s and 1s.
    *   `gt_num`: Total number of ground truth items.
    *   `mrr`: Mean Reciprocal Rank. Reciprocal rank is $1 / \text{rank of first correct item}$.
    *   `map`: Mean Average Precision. Average Precision is $\frac{1}{gt\_num} \sum_{k=1}^n (Precision(k) \times rel(k))$.
    *   Return values: `(mean_value, list_of_individual_values)`.

    *   *Duplication*: Both `mrr` and `map` handle the input normalization (checking if it's a single tuple or a list) in the exact same way.
    *   *Complexity*: The loops are simple, but the logic for calculating individual metrics can be extracted to helper methods to improve readability.
    *   *Naming*: `is_single` is okay, but the logic can be streamlined.
    *   *Docstrings*: The docstrings are slightly confusing (mentioning "recall" when they mean "MRR" or "MAP"). While I shouldn't change the *behavior*, I can clean up the internal implementation.
    *   *Dependencies*: `numpy` is used only for `np.mean`. This can be replaced with standard Python `sum(list) / len(list)` to reduce dependency overhead if desired, but the prompt asks to refactor, and keeping `numpy` is fine. However, `float(np.mean(rrs))` is a bit redundant.

    *   Create a private helper method `_ensure_list(data)` to handle the input normalization.
    *   Create private helper methods `_calculate_rr(results)` and `_calculate_ap(results, gt_num)` to isolate the core logic.
    *   Keep the public API (`mrr` and `map`) exactly as they are.

    *   *MRR Logic*:
        ```python
        for i, val in enumerate(results):
            if val == 1:
                return 1.0 / (i + 1)
        return 0.0
        ```

    *   *MAP Logic*:
        ```python
        hits = 0
        sum_prec = 0.0
        for i, val in enumerate(results):
            if val == 1:
                hits += 1
                sum_prec += hits / (i + 1)
        return sum_prec / gt_num if gt_num > 0 else 0.0
        ```

    *   *Input Normalization*:
        ```python
        def _ensure_list(data):
            return [data] if isinstance(data, tuple) else data
        ```

    *   *Mean Calculation*:
        ```python
        def _calculate_mean(values):
            return float(np.mean(values)) if values else 0.0
        ```

    *   Class name: `MetricsCalculator2` (Check)
    *   Method names: `mrr`, `map` (Check)
    *   Signatures: `mrr(data)`, `map(data)` (Check)
    *   Return values: `(mean, list)` (Check)
    *   Behavior:
        *   `mrr(([1, 0, 1, 0], 4))` -> `1.0, [1.0]`
        *   `mrr([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])` -> `0.75, [1.0, 0.5]`
        *   `map(([1, 0, 1, 0], 4))` -> `0.4166..., [0.4166...]`
        *   `map([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])` -> `0.333..., [0.4166..., 0.25]`

    *   The `__init__` is empty, can be removed or kept. I'll keep it for minimal change to structure, though it's useless.
    *   The methods are `@staticmethod`. I will keep them as such.

    *   `mrr` logic:
        - `([1, 0, 1, 0], 4)`: first 1 at index 0. RR = 1/1 = 1.0. Mean = 1.0. List = [1.0]. Correct.
        - `([0, 1, 0, 1], 4)`: first 1 at index 1. RR = 1/2 = 0.5. Mean = (1.0+0.5)/2 = 0.75. List = [1.0, 0.5]. Correct.
    *   `map` logic:
        - `([1, 0, 1, 0], 4)`:
            - i=0, val=1: hits=1, sum_prec = 1/1 = 1.0
            - i=1, val=0: skip
            - i=2, val=1: hits=2, sum_prec = 1.0 + 2/3 = 1.666...
            - i=3, val=0: skip
            - AP = 1.666... / 4 = 0.4166... Correct.
        - `([0, 1, 0, 1], 4)`:
            - i=0, val=0: skip
            - i=1, val=1: hits=1, sum_prec = 1/2 = 0.5
            - i=2, val=0: skip
            - i=3, val=1: hits=2, sum_prec = 0.5 + 2/4 = 1.0
            - AP = 1.0 / 4 = 0.25. Correct.

    *   Remove duplication of input handling.
    *   Extract logic into small, focused methods.
    *   Maintain the exact public interface.</thought>```python
import numpy as np


class MetricsCalculator2:
    """
    The class provides to calculate Mean Reciprocal Rank (MRR) and Mean Average Precision (MAP) 
    based on input data, where MRR measures the ranking quality and MAP measures the average precision.
    """

    def __init__(self):
        pass

    @staticmethod
    def mrr(data):
        """
        compute the MRR of the input data. MRR is a widely used evaluation index. It is the mean of reciprocal rank.
        :param data: the data must be a tuple, list 0,1,eg.([1,0,...],5).  In each tuple (actual result,ground truth num),ground truth num is the total ground num.
         ([1,0,...],5),
        or list of tuple eg. [([1,0,1,...],5),([1,0,...],6),([0,0,...],5)].
        1 stands for a correct answer, 0 stands for a wrong answer.
        :return: if input data is list, return the recall of this list. if the input data is list of list, return the
        average recall on all list. The second return value is a list of precision for each input.
        >>> MetricsCalculator2.mrr(([1, 0, 1, 0], 4))
        1.0, [1.0]
        >>> MetricsCalculator2.mrr([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])
        0.75, [1.0, 0.5]
        """
        normalized_data = MetricsCalculator2._ensure_list(data)
        rrs = [MetricsCalculator2._calculate_rr(results) for results, _ in normalized_data]
        
        mean_rr = float(np.mean(rrs)) if rrs else 0.0
        return mean_rr, rrs

    @staticmethod
    def map(data):
        """
        compute the MAP of the input data. MAP is a widely used evaluation index. It is the mean of AP (average precision).
        :param data: the data must be a tuple, list 0,1,eg.([1,0,...],5).  In each tuple (actual result,ground truth num),ground truth num is the total ground num.
         ([1,0,...],5),
        or list of tuple eg. [([1,0,1,...],5),([1,0,...],6),([0,0,...],5)].
        1 stands for a correct answer, 0 stands for a wrong answer.
        :return: if input data is list, return the recall of this list. if the input data is list of list, return the
        average recall on all list. The second return value is a list of precision for each input.
        >>> MetricsCalculator2.map(([1, 0, 1, 0], 4))
        0.41666666666666663, [0.41666666666666663]
        >>> MetricsCalculator2.map([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])
        0.3333333333333333, [0.41666666666666663, 0.25]
        """
        normalized_data = MetricsCalculator2._ensure_list(data)
        aps = [MetricsCalculator2._calculate_ap(results, gt_num) for results, gt_num in normalized_data]
        
        mean_ap = float(np.mean(aps)) if aps else 0.0
        return mean_ap, aps

    @staticmethod
    def _ensure_list(data):
        """Ensures the input data is a list of tuples."""
        return [data] if isinstance(data, tuple) else data

    @staticmethod
    def _calculate_rr(results):
        """Calculates the Reciprocal Rank for a single result set."""
        for i, val in enumerate(results):
            if val == 1:
                return 1.0 / (i + 1)
        return 0.0

    @staticmethod
    def _calculate_ap(results, gt_num):
        """Calculates the Average Precision for a single result set."""
        if gt_num <= 0:
            return 0.0
            
        hits = 0
        sum_prec = 0.0
        for i, val in enumerate(results):
            if val == 1:
                hits += 1
                sum_prec += hits / (i + 1)
        
        return sum_prec / gt_num
```