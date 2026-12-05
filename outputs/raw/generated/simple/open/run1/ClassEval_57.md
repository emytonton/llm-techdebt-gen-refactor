<thought>*   Class: `MetricsCalculator2`
    *   Methods: `mrr(data)` and `map(data)` (both static).
    *   Input `data`:
        *   Can be a single tuple: `([1, 0, ...], ground_truth_num)`
        *   Can be a list of tuples: `[([1, 0, ...], ground_truth_num), ...]`
    *   `1` = correct, `0` = wrong.
    *   `ground_truth_num` = total number of ground truth items.

    *   MRR = Mean of Reciprocal Rank.
    *   Reciprocal Rank (RR) for a single query: $1 / \text{rank of the first correct item}$. If no correct item is found, RR = 0.
    *   If `data` is a single tuple:
        *   Find the index of the first `1` in the list.
        *   Rank = index + 1.
        *   RR = 1 / Rank.
        *   Return (RR, [RR]).
    *   If `data` is a list of tuples:
        *   Calculate RR for each tuple.
        *   MRR = mean of all RRs.
        *   Return (MRR, [RR1, RR2, ...]).

    *   Example 1: `mrr(([1, 0, 1, 0], 4))`
        *   First `1` is at index 0. Rank = 1. RR = 1/1 = 1.0.
        *   Return: `1.0, [1.0]`
    *   Example 2: `mrr([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])`
        *   Tuple 1: First `1` at index 0. RR = 1.0.
        *   Tuple 2: First `1` at index 1. RR = 1/2 = 0.5.
        *   MRR = (1.0 + 0.5) / 2 = 0.75.
        *   Return: `0.75, [1.0, 0.5]`

    *   MAP = Mean of Average Precision (AP).
    *   AP for a single query: $\frac{1}{\text{ground\_truth\_num}} \sum_{k=1}^{n} (P(k) \times \text{rel}(k))$
        *   $P(k)$ is the precision at rank $k$.
        *   $\text{rel}(k)$ is 1 if the item at rank $k$ is relevant, 0 otherwise.
        *   $n$ is the number of retrieved items.
    *   If `data` is a single tuple:
        *   Calculate AP.
        *   Return (AP, [AP]).
    *   If `data` is a list of tuples:
        *   Calculate AP for each tuple.
        *   MAP = mean of all APs.
        *   Return (MAP, [AP1, AP2, ...]).

    *   Example 1: `map(([1, 0, 1, 0], 4))`
        *   Ground truth num = 4.
        *   Rank 1: rel=1, precision = 1/1 = 1.0.
        *   Rank 2: rel=0, precision = 1/2 = 0.5.
        *   Rank 3: rel=1, precision = 2/3 = 0.666...
        *   Rank 4: rel=0, precision = 2/4 = 0.5.
        *   AP = (1.0 * 1 + 0.666... * 1) / 4 = (1 + 0.666...) / 4 = 1.666... / 4 = 0.41666...
        *   Return: `0.41666666666666663, [0.41666666666666663]`
    *   Example 2: `map([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])`
        *   Tuple 1: AP = 0.41666...
        *   Tuple 2:
            *   Rank 1: rel=0, prec=0/1=0.
            *   Rank 2: rel=1, prec=1/2=0.5.
            *   Rank 3: rel=0, prec=1/3=0.333...
            *   Rank 4: rel=1, prec=2/4=0.5.
            *   AP = (0.5 * 1 + 0.5 * 1) / 4 = 1.0 / 4 = 0.25.
        *   MAP = (0.41666... + 0.25) / 2 = 0.6666... / 2 = 0.3333...
        *   Return: `0.3333333333333333, [0.41666666666666663, 0.25]`

    *   Need to handle the input type: `tuple` vs `list of tuples`.
    *   A simple way to handle this is to wrap a single tuple in a list and then process it.

    *   `mrr` logic:
        ```python
        def calculate_rr(item):
            results, gt_num = item
            for i, val in enumerate(results):
                if val == 1:
                    return 1.0 / (i + 1)
            return 0.0
        ```

    *   `map` logic:
        ```python
        def calculate_ap(item):
            results, gt_num = item
            hits = 0
            sum_prec = 0.0
            for i, val in enumerate(results):
                if val == 1:
                    hits += 1
                    sum_prec += hits / (i + 1)
            return sum_prec / gt_num if gt_num > 0 else 0.0
        ```

    *   Handling the return format:
        ```python
        is_single = isinstance(data, tuple)
        if is_single:
            data = [data]
        
        # process data...
        
        # return (mean, list_of_values)
        ```

    *   `mrr(([1, 0, 1, 0], 4))` -> `1.0, [1.0]` (Correct)
    *   `mrr([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])` -> `0.75, [1.0, 0.5]` (Correct)
    *   `map(([1, 0, 1, 0], 4))` -> `0.41666666666666663, [0.41666666666666663]` (Correct)
    *   `map([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])` -> `0.3333333333333333, [0.41666666666666663, 0.25]` (Correct)

    *   Import `numpy as np`.
    *   Class `MetricsCalculator2`.
    *   `__init__` (empty).
    *   `mrr` static method.
    *   `map` static method.

    *   Wait, the docstring says: "if input data is list, return the recall of this list. if the input data is list of list, return the average recall on all list."
    *   This is confusing because the method is `mrr` (Mean Reciprocal Rank) and `map` (Mean Average Precision), but the docstring mentions "recall" and "precision".
    *   Looking at the examples provided in the docstring:
        *   `mrr(([1, 0, 1, 0], 4))` returns `1.0, [1.0]`.
        *   `mrr([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])` returns `0.75, [1.0, 0.5]`.
    *   These examples clearly follow the MRR logic (1/1 and (1/1 + 1/2)/2).
    *   Similarly for `map`, the examples follow the MAP logic.
    *   I will ignore the word "recall" in the docstring's return description and follow the examples and the method names.

    *   `mrr` input: `([1, 0, 1, 0], 4)` is a tuple.
    *   `mrr` input: `[([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)]` is a list of tuples.
    *   The logic `isinstance(data, tuple)` should work.

    *   `map` input: `([1, 0, 1, 0], 4)` is a tuple.
    *   `map` input: `[([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)]` is a list of tuples.
    *   The logic `isinstance(data, tuple)` should work.

    *   `mrr` return: `(mean_rr, [rr1, rr2, ...])`
    *   `map` return: `(mean_ap, [ap1, ap2, ...])`

    *   `mrr` logic:
        ```python
        def mrr(data):
            is_single = isinstance(data, tuple)
            if is_single:
                data = [data]
            
            rrs = []
            for results, gt_num in data:
                rr = 0.0
                for i, val in enumerate(results):
                    if val == 1:
                        rr = 1.0 / (i + 1)
                        break
                rrs.append(rr)
            
            return np.mean(rrs), rrs
        ```

    *   `map` logic:
        ```python
        def map(data):
            is_single = isinstance(data, tuple)
            if is_single:
                data = [data]
            
            aps = []
            for results, gt_num in data:
                hits = 0
                sum_prec = 0.0
                for i, val in enumerate(results):
                    if val == 1:
                        hits += 1
                        sum_prec += hits / (i + 1)
                ap = sum_prec / gt_num if gt_num > 0 else 0.0
                aps.append(ap)
            
            return np.mean(aps), aps
        ```

    *   Wait, the docstring for `mrr` says: `>>> MetricsCalculator2.mrr(([1, 0, 1, 0], 4))` then `>>> MetricsCalculator2.mrr([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])` and then the expected outputs `1.0, [1.0]` and `0.75, [1.0, 0.5]`.
    *   This confirms the return type is a tuple containing a float and a list of floats.

    *   `np.mean` returns a numpy float. The examples show standard floats. `float(np.mean(rrs))` might be safer, but `np.mean` is usually fine.

    *   `mrr(([1, 0, 1, 0], 4))`
        *   `is_single` = True. `data` = `[([1, 0, 1, 0], 4)]`.
        *   `results` = `[1, 0, 1, 0]`, `gt_num` = 4.
        *   `i=0, val=1` -> `rr = 1.0 / 1 = 1.0`. Break.
        *   `rrs` = `[1.0]`.
        *   `np.mean([1.0])` = 1.0.
        *   Return `(1.0, [1.0])`. Correct.

    *   `mrr([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])`
        *   `is_single` = False. `data` = `[([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)]`.
        *   Tuple 1: `rr = 1.0`.
        *   Tuple 2: `i=0, val=0`; `i=1, val=1` -> `rr = 1.0 / 2 = 0.5`. Break.
        *   `rrs` = `[1.0, 0.5]`.
        *   `np.mean([1.0, 0.5])` = 0.75.
        *   Return `(0.75, [1.0, 0.5])`. Correct.

    *   `map(([1, 0, 1, 0], 4))`
        *   `is_single` = True. `data` = `[([1, 0, 1, 0], 4)]`.
        *   `results` = `[1, 0, 1, 0]`, `gt_num` = 4.
        *   `i=0, val=1` -> `hits=1, sum_prec=1/1=1.0`.
        *   `i=1, val=0`.
        *   `i=2, val=1` -> `hits=2, sum_prec=1.0 + 2/3 = 1.666...`.
        *   `i=3, val=0`.
        *   `ap = 1.666... / 4 = 0.41666...`.
        *   `aps` = `[0.41666...]`.
        *   `np.mean([0.41666...])` = 0.41666...
        *   Return `(0.41666..., [0.41666...])`. Correct.

    *   `map([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])`
        *   `is_single` = False.
        *   Tuple 1: `ap = 0.41666...`.
        *   Tuple 2: `results` = `[0, 1, 0, 1]`, `gt_num` = 4.
            *   `i=0, val=0`.
            *   `i=1, val=1` -> `hits=1, sum_prec=1/2=0.5`.
            *   `i=2, val=0`.
            *   `i=3, val=1` -> `hits=2, sum_prec=0.5 + 2/4=1.0`.
            *   `ap = 1.0 / 4 = 0.25`.
        *   `aps` = `[0.41666..., 0.25]`.
        *   `np.mean([0.41666..., 0.25])` = 0.3333...
        *   Return `(0.3333..., [0.41666..., 0.25])`. Correct.

    *   The docstring says: "if input data is list, return the recall of this list. if the input data is list of list, return the average recall on all list."
    *   This is almost certainly a copy-paste error in the provided docstring, as the method is `mrr` and `map`, and the examples show MRR and MAP. I will stick to the examples.

    *   `import numpy as np`
    *   `class MetricsCalculator2:`
    *   `def __init__(self): pass`
    *   `@staticmethod def mrr(data): ...`
    *   `@staticmethod def map(data): ...`

    *   Wait, one detail: `np.mean` returns a `numpy.float64`. To be perfectly safe and match the expected output format (which looks like standard Python floats), I'll use `float(np.mean(rrs))`.

    *   `mrr` input: `([1, 0, 1, 0], 4)` is a tuple.
    *   `mrr` input: `[([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)]` is a list.
    *   `isinstance(data, tuple)` will correctly distinguish these.

    *   `map` input: `([1, 0, 1, 0], 4)` is a tuple.
    *   `map` input: `[([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)]` is a list.
    *   `isinstance(data, tuple)` will correctly distinguish these.

    *   What if `data` is an empty list? `np.mean` would raise a warning/error.
    *   What if `gt_num` is 0? Handled by `if gt_num > 0 else 0.0`.
    *   What if `results` is empty? `rrs` will be `0.0` (for MRR) or `0.0` (for MAP).

    *   The docstring says: "if input data is list, return the recall of this list. if the input data is list of list, return the average recall on all list."
    *   Wait, "if input data is list" (meaning a single tuple `([1,0], 5)`) "return the recall" (meaning the RR or AP).
    *   "if the input data is list of list" (meaning a list of tuples `[([1,0], 5), ([1,0], 6)]`) "return the average recall" (meaning the MRR or MAP).
    *   This matches my logic.

    *   `mrr(([1, 0, 1, 0], 4))` -> `1.0, [1.0]`
    *   `mrr([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])` -> `0.75, [1.0, 0.5]`
    *   `map(([1, 0, 1, 0], 4))` -> `0.41666666666666663, [0.41666666666666663]`
    *   `map([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])` -> `0.3333333333333333, [0.41666666666666663, 0.25]`
    *   All match.</thought>```python
import numpy as np


class MetricsCalculator2:
    """
    The class provides to calculate Mean Reciprocal Rank (MRR) and Mean Average Precision (MAP) based on input data, where MRR measures the ranking quality and MAP measures the average precision.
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
        is_single = isinstance(data, tuple)
        if is_single:
            data = [data]

        rrs = []
        for results, gt_num in data:
            rr = 0.0
            for i, val in enumerate(results):
                if val == 1:
                    rr = 1.0 / (i + 1)
                    break
            rrs.append(rr)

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
        is_single = isinstance(data, tuple)
        if is_single:
            data = [data]

        aps = []
        for results, gt_num in data:
            hits = 0
            sum_prec = 0.0
            for i, val in enumerate(results):
                if val == 1:
                    hits += 1
                    sum_prec += hits / (i + 1)
            
            ap = sum_prec / gt_num if gt_num > 0 else 0.0
            aps.append(ap)

        mean_ap = float(np.mean(aps)) if aps else 0.0
        return mean_ap, aps
```