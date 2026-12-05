<thought>*   Class: `MetricsCalculator2`
    *   Methods: `mrr(data)` and `map(data)` (both static).
    *   Input `data`:
        *   Can be a single tuple: `([1, 0, ...], ground_truth_num)`
        *   Can be a list of tuples: `[([1, 0, ...], ground_truth_num), ...]`
    *   `1` = correct, `0` = wrong.
    *   `ground_truth_num` = total number of ground truth items.

    *   MRR = Mean of Reciprocal Rank.
    *   Reciprocal Rank (RR) for a single query: $1 / \text{rank of the first correct item}$. If no correct item, RR = 0.
    *   If `data` is a single tuple: return (RR, [RR]).
    *   If `data` is a list of tuples: return (mean of RRs, [RR1, RR2, ...]).
    *   Example 1: `([1, 0, 1, 0], 4)` -> First '1' is at index 0 (rank 1). RR = 1/1 = 1.0. Return `(1.0, [1.0])`.
    *   Example 2: `[([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)]`
        *   Query 1: First '1' at rank 1. RR = 1.0.
        *   Query 2: First '1' at rank 2. RR = 1/2 = 0.5.
        *   Mean = (1.0 + 0.5) / 2 = 0.75. Return `(0.75, [1.0, 0.5])`.

    *   MAP = Mean of Average Precision (AP).
    *   AP for a single query: $\frac{1}{\text{ground\_truth\_num}} \sum_{k=1}^{n} (P(k) \times \text{rel}(k))$, where $P(k)$ is precision at rank $k$ and $\text{rel}(k)$ is 1 if item at rank $k$ is correct, 0 otherwise.
    *   If `data` is a single tuple: return (AP, [AP]).
    *   If `data` is a list of tuples: return (mean of APs, [AP1, AP2, ...]).
    *   Example 1: `([1, 0, 1, 0], 4)`
        *   Rank 1: rel=1, P(1)=1/1=1.0.
        *   Rank 2: rel=0, P(2)=1/2=0.5.
        *   Rank 3: rel=1, P(3)=2/3=0.666...
        *   Rank 4: rel=0, P(4)=2/4=0.5.
        *   AP = (1.0 * 1 + 0.666... * 1) / 4 = (1 + 0.666...) / 4 = 1.666... / 4 = 0.41666...
        *   Return `(0.41666..., [0.41666...])`.
    *   Example 2: `[([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)]`
        *   Query 1: AP = 0.41666...
        *   Query 2: `([0, 1, 0, 1], 4)`
            *   Rank 1: rel=0, P(1)=0/1=0.
            *   Rank 2: rel=1, P(2)=1/2=0.5.
            *   Rank 3: rel=0, P(3)=1/3=0.333...
            *   Rank 4: rel=1, P(4)=2/4=0.5.
            *   AP = (0.5 * 1 + 0.5 * 1) / 4 = 1.0 / 4 = 0.25.
        *   Mean = (0.41666... + 0.25) / 2 = 0.666... / 2 = 0.333...
        *   Return `(0.333..., [0.41666..., 0.25])`.

    *   The input can be a single tuple or a list of tuples. I should normalize the input to a list of tuples first to avoid code duplication.
    *   `mrr` logic:
        *   Find index of first `1`.
        *   If found, $RR = 1 / (\text{index} + 1)$.
        *   Else, $RR = 0$.
    *   `map` logic:
        *   Iterate through the list of results.
        *   Keep track of `correct_count`.
        *   Sum `(correct_count / rank)` whenever a `1` is encountered.
        *   Divide sum by `ground_truth_num`.

    *   `mrr` docstring says: "if input data is list, return the recall of this list. if the input data is list of list, return the average recall on all list."
    *   Wait, the docstring says "recall" but the method is `mrr`. This is likely a typo in the provided docstring. I should implement MRR as described by the name and the examples.
    *   Similarly for `map`, it says "return the recall" but it should be "average precision".
    *   The examples are the source of truth.

    *   `mrr(([1, 0, 1, 0], 4))` -> `1.0, [1.0]`
    *   `mrr([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])` -> `0.75, [1.0, 0.5]`
    *   `map(([1, 0, 1, 0], 4))` -> `0.41666666666666663, [0.41666666666666663]`
    *   `map([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])` -> `0.3333333333333333, [0.41666666666666663, 0.25]`

    *   `isinstance(data, tuple)`: Single case.
    *   `isinstance(data, list)`: Multiple cases.
    *   Handle empty lists or cases where no correct answers are found.

    *   `mrr` helper: `_calculate_rr(results)`
    *   `map` helper: `_calculate_ap(results, ground_truth_num)`

    *   `mrr` logic:
        ```python
        def _calculate_rr(results):
            for i, val in enumerate(results):
                if val == 1:
                    return 1.0 / (i + 1)
            return 0.0
        ```
    *   `map` logic:
        ```python
        def _calculate_ap(results, ground_truth_num):
            if ground_truth_num == 0:
                return 0.0
            score = 0.0
            num_hits = 0
            for i, val in enumerate(results):
                if val == 1:
                    num_hits += 1
                    score += num_hits / (i + 1)
            return score / ground_truth_num
        ```

    *   `mrr` and `map` methods:
        ```python
        is_single = isinstance(data, tuple)
        data_list = [data] if is_single else data
        
        # calculate scores...
        
        mean_score = np.mean(scores)
        return mean_score, scores
        ```

    *   PEP 8.
    *   Short methods.
    *   No deep nesting.
    *   Clear names.
    *   `numpy` is imported, so `np.mean` is fine.

    *   `mrr(([1, 0, 1, 0], 4))`
        *   `data_list = [([1, 0, 1, 0], 4)]`
        *   `scores = [1.0]`
        *   `mean = 1.0`
        *   Return `(1.0, [1.0])` - Matches.
    *   `mrr([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])`
        *   `data_list = [([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)]`
        *   `scores = [1.0, 0.5]`
        *   `mean = 0.75`
        *   Return `(0.75, [1.0, 0.5])` - Matches.
    *   `map(([1, 0, 1, 0], 4))`
        *   `data_list = [([1, 0, 1, 0], 4)]`
        *   `scores = [0.41666...]`
        *   `mean = 0.41666...`
        *   Return `(0.41666..., [0.41666...])` - Matches.
    *   `map([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])`
        *   `data_list = [([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)]`
        *   `scores = [0.41666..., 0.25]`
        *   `mean = 0.333...`
        *   Return `(0.333..., [0.41666..., 0.25])` - Matches.

    *   The docstring says "if input data is list, return the recall of this list. if the input data is list of list, return the average recall on all list."
    *   This is confusing because the input is described as a tuple `([1,0,...], 5)` or a list of tuples `[([1,0,...], 5), ...]`.
    *   The examples show that if a single tuple is passed, it's treated as a single query. If a list of tuples is passed, it's treated as multiple queries.
    *   The return value is always `(mean, list_of_individual_scores)`.

    *   `mrr` and `map` are static methods.
    *   I'll use a helper method for the core calculation to keep the main methods clean. Since they are static, the helpers should also be static or just internal functions. I'll make them static methods.

    *   `mrr` logic:
        ```python
        @staticmethod
        def _compute_rr(results):
            for i, val in enumerate(results):
                if val == 1:
                    return 1.0 / (i + 1)
            return 0.0
        ```
    *   `map` logic:
        ```python
        @staticmethod
        def _compute_ap(results, ground_truth_num):
            if ground_truth_num == 0:
                return 0.0
            score = 0.0
            hits = 0
            for i, val in enumerate(results):
                if val == 1:
                    hits += 1
                    score += hits / (i + 1)
            return score / ground_truth_num
        ```

    *   Wait, the docstring for `mrr` says: `>>> MetricsCalculator2.mrr(([1, 0, 1, 0], 4))` then `>>> MetricsCalculator2.mrr([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])`.
    *   And the expected outputs are `1.0, [1.0]` and `0.75, [1.0, 0.5]`.
    *   This confirms the return type is `(float, list)`.

    *   `import numpy as np`
    *   `class MetricsCalculator2`
    *   `__init__`
    *   `mrr`
    *   `map`
    *   Helper methods `_compute_rr` and `_compute_ap`.

    *   `data` is a tuple `([1, 0], 5)` or a list of tuples `[([1, 0], 5), ([0, 1], 6)]`.
    *   If `data` is a tuple, `data_list = [data]`.
    *   If `data` is a list, `data_list = data`.
    *   This handles both cases.

    *   `mrr` logic:
        ```python
        scores = [MetricsCalculator2._compute_rr(res) for res, gt in data_list]
        ```
    *   `map` logic:
        ```python
        scores = [MetricsCalculator2._compute_ap(res, gt) for res, gt in data_list]
        ```

    *   `np.mean` returns a numpy float. The examples show standard floats. `float(np.mean(scores))` ensures it's a standard Python float.

    *   `mrr` docstring: "if input data is list, return the recall of this list. if the input data is list of list, return the average recall on all list."
    *   This is definitely a copy-paste error in the prompt's docstring (it says "recall" instead of "MRR" or "MAP"). I will follow the logic of the examples and the method names.

    *   `mrr(([1, 0, 1, 0], 4))` -> `(1.0, [1.0])`
    *   `mrr([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])` -> `(0.75, [1.0, 0.5])`
    *   `map(([1, 0, 1, 0], 4))` -> `(0.41666666666666663, [0.41666666666666663])`
    *   `map([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])` -> `(0.3333333333333333, [0.41666666666666663, 0.25])`

    *   Wait, the docstring examples are written as:
        ```
        >>> MetricsCalculator2.mrr(([1, 0, 1, 0], 4))
        >>> MetricsCalculator2.mrr([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])
        1.0, [1.0]
        0.75, [1.0, 0.5]
        ```
        This is slightly non-standard doctest format, but it clearly maps the first call to the first output and the second call to the second output.

    *   `mrr` and `map` are static.
    *   `_compute_rr` and `_compute_ap` are static.
    *   Input normalization: `data_list = [data] if isinstance(data, tuple) else data`.
    *   `np.mean` for the average.
    *   Return `(float, list)`.

    *   `ground_truth_num` is used in MAP.
    *   `mrr` only cares about the first correct item.
    *   `map` cares about all correct items and the total number of ground truth items.

    *   `mrr` logic:
        *   `([1, 0, 1, 0], 4)`: first 1 at index 0. RR = 1/1 = 1.0.
        *   `([0, 1, 0, 1], 4)`: first 1 at index 1. RR = 1/2 = 0.5.
        *   Mean = (1.0 + 0.5) / 2 = 0.75.
    *   `map` logic:
        *   `([1, 0, 1, 0], 4)`:
            *   Rank 1: hit, P=1/1=1.0
            *   Rank 3: hit, P=2/3=0.666...
            *   AP = (1.0 + 0.666...) / 4 = 0.41666...
        *   `([0, 1, 0, 1], 4)`:
            *   Rank 2: hit, P=1/2=0.5
            *   Rank 4: hit, P=2/4=0.5
            *   AP = (0.5 + 0.5) / 4 = 0.25.
        *   Mean = (0.41666... + 0.25) / 2 = 0.333...

    *   Everything matches.</thought>```python
import numpy as np


class MetricsCalculator2:
    """
    The class provides to calculate Mean Reciprocal Rank (MRR) and Mean Average Precision (MAP) 
    based on input data, where MRR measures the ranking quality and MAP measures the average precision.
    """

    def __init__(self):
        pass

    @staticmethod
    def _compute_rr(results):
        """Helper to compute Reciprocal Rank for a single query."""
        for i, val in enumerate(results):
            if val == 1:
                return 1.0 / (i + 1)
        return 0.0

    @staticmethod
    def _compute_ap(results, ground_truth_num):
        """Helper to compute Average Precision for a single query."""
        if ground_truth_num == 0:
            return 0.0
        
        score = 0.0
        hits = 0
        for i, val in enumerate(results):
            if val == 1:
                hits += 1
                score += hits / (i + 1)
        
        return score / ground_truth_num

    @staticmethod
    def mrr(data):
        """
        compute the MRR of the input data. MRR is a widely used evaluation index. It is the mean of reciprocal rank.
        :param data: the data must be a tuple, list 0,1,eg.([1,0,...],5).  In each tuple (actual result,ground truth num),
         ground truth num is the total ground num.
         ([1,0,...],5),
        or list of tuple eg. [([1,0,1,...],5),([1,0,...],6),([0,0,...],5)].
        1 stands for a correct answer, 0 stands for a wrong answer.
        :return: if input data is tuple, return the RR of this query. if the input data is list of tuples, 
        return the average RR on all queries. The second return value is a list of RR for each input.
        >>> MetricsCalculator2.mrr(([1, 0, 1, 0], 4))
        1.0, [1.0]
        >>> MetricsCalculator2.mrr([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])
        0.75, [1.0, 0.5]
        """
        # Normalize input to a list of tuples
        data_list = [data] if isinstance(data, tuple) else data
        
        # Calculate Reciprocal Rank for each query
        scores = [MetricsCalculator2._compute_rr(res) for res, gt in data_list]
        
        # Calculate mean of RRs
        mean_score = float(np.mean(scores)) if scores else 0.0
        
        return mean_score, scores

    @staticmethod
    def map(data):
        """
        compute the MAP of the input data. MAP is a widely used evaluation index. It is the mean of AP (average precision).
        :param data: the data must be a tuple, list 0,1,eg.([1,0,...],5).  In each tuple (actual result,ground truth num), 
         ground truth num is the total ground num.
         ([1,0,...],5),
        or list of tuple eg. [([1,0,1,...],5),([1,0,...],6),([0,0,...],5)].
        1 stands for a correct answer, 0 stands for a wrong answer.
        :return: if input data is tuple, return the AP of this query. if the input data is list of tuples, 
        return the average AP on all queries. The second return value is a list of AP for each input.
        >>> MetricsCalculator2.map(([1, 0, 1, 0], 4))
        0.41666666666666663, [0.41666666666666663]
        >>> MetricsCalculator2.map([([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)])
        0.3333333333333333, [0.41666666666666663, 0.25]
        """
        # Normalize input to a list of tuples
        data_list = [data] if isinstance(data, tuple) else data
        
        # Calculate Average Precision for each query
        scores = [MetricsCalculator2._compute_ap(res, gt) for res, gt in data_list]
        
        # Calculate mean of APs
        mean_score = float(np.mean(scores)) if scores else 0.0
        
        return mean_score, scores
```