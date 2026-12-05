<thought>*   Class: `MetricsCalculator`
    *   Purpose: Calculate precision, recall, F1 score, and accuracy.
    *   State: `true_positives`, `false_positives`, `false_negatives`, `true_negatives`.
    *   Methods:
        *   `__init__`: Initializes counters to 0.
        *   `update(predicted_labels, true_labels)`: Increments counters based on pairs of labels.
        *   `precision(predicted_labels, true_labels)`: Resets state, updates, calculates precision.
        *   `recall(predicted_labels, true_labels)`: Resets state, updates, calculates recall.
        *   `f1_score(predicted_labels, true_labels)`: Calls `precision` and `recall`, calculates F1.
        *   `accuracy(predicted_labels, true_labels)`: Resets state, updates, calculates accuracy.

    *   *State Management:* The class maintains state (`self.true_positives`, etc.), but the public methods (`precision`, `recall`, `accuracy`) call `self.__init__()` to reset that state every time. This is a major code smell. The class is acting like a utility class with state that it doesn't actually want to persist across different metric calls.
    *   *Duplication:* `precision`, `recall`, and `accuracy` all repeat the pattern: `self.__init__()` -> `self.update(...)` -> calculation.
    *   *Complexity in `update`:* The `if/elif` chain is simple but can be more concise.
    *   *Inefficiency in `f1_score`:* `f1_score` calls `precision` and `recall`. Since both `precision` and `recall` call `self.__init__()` and `self.update(...)`, the labels are iterated over twice.
    *   *Division by Zero:* Handled correctly (returns 0.0), but the logic is repeated.

    *   *Decouple State:* Since the public methods take labels as arguments and reset the state, the state doesn't need to be an instance attribute that persists. However, the prompt says "keep the class name, all public method names, their signatures and return values exactly as they are."
    *   *Helper Method for Calculation:* Create a private method to calculate the confusion matrix (TP, FP, FN, TN) from the labels to avoid repeating `self.__init__()` and `self.update()`.
    *   *Optimize `f1_score`:* Calculate the confusion matrix once and then derive precision and recall from those values.
    *   *Clean up `update`:* Use a more Pythonic way to count or keep it simple but clean.

    *   *Option A: Keep state in `self` but use a helper.*
    *   *Option B: Move the counting logic to a static or private method that returns a tuple/dict.*

    Let's go with a private helper `_get_counts(predicted, true)` that returns the four values. This removes the need to call `self.__init__()` (which is a very weird way to reset state) and makes the code stateless and thread-safe.

    *Wait*, the prompt says "keep the class name, all public method names, their signatures and return values exactly as they are." It doesn't forbid adding private methods.

    *Refining the `update` logic:*
    Instead of:
    ```python
    for p, t in zip(predicted_labels, true_labels):
        if p == 1 and t == 1: self.true_positives += 1
        ...
    ```
    We can use:
    ```python
    tp = sum(1 for p, t in zip(predicted_labels, true_labels) if p == 1 and t == 1)
    ...
    ```
    But that's 4 passes. A single pass is better.

    *Refining the `f1_score` logic:*
    To avoid double-counting, `f1_score` should calculate the counts once.

    *   `__init__`: Keep it for compatibility, though it might become unused if we move to a helper. Actually, `update` is a public method, so it *must* modify the state of the object.
    *   `update`: Must update `self.true_positives`, etc.
    *   `precision`, `recall`, `accuracy`: Must take labels, reset state, update, and return value.
    *   `f1_score`: Must take labels and return value.

    *Crucial realization:* The current implementation of `precision`, `recall`, and `accuracy` *resets* the object's state. This means if a user calls `update()` and then `precision()`, the `update()` call is effectively ignored. This is weird behavior, but the prompt says "external behavior must not change".

    *   `_calculate_counts(predicted, true)`: A private method that returns `(tp, fp, fn, tn)`.
    *   `update(predicted, true)`: Updates `self` attributes.
    *   `precision(predicted, true)`: Calls `_calculate_counts`, returns precision.
    *   `recall(predicted, true)`: Calls `_calculate_counts`, returns recall.
    *   `accuracy(predicted, true)`: Calls `_calculate_counts`, returns accuracy.
    *   `f1_score(predicted, true)`: Calls `_calculate_counts`, calculates p and r, returns f1.

    *Wait*, if I use `_calculate_counts`, I'm not calling `self.update()`. Does that change behavior?
    The original code:
    `precision` -> `self.__init__()` -> `self.update()` -> calculation.
    `self.update()` modifies `self.true_positives` etc.
    So after calling `precision([1], [1])`, `self.true_positives` is 1.
    If I use a helper that returns a tuple and doesn't touch `self`, the state of the object after calling `precision` will be different (it will remain whatever it was before).

    *Correction:* To maintain *exact* external behavior, the public methods must still modify the instance attributes because `update` is a public method and the other methods call it.

    *Wait*, let's look at the original code again.
    `precision` calls `self.__init__()` then `self.update()`.
    This means `self.true_positives` is reset to 0, then incremented based on the provided labels.
    So, after `mc.precision([1], [1])`, `mc.true_positives` is 1.
    If I want to keep this behavior, I must ensure the instance attributes are updated.

    *Revised Plan:*
    1.  Keep `__init__` as is.
    2.  Keep `update` as is (or clean up the loop).
    3.  Create a helper `_reset_and_update(predicted, true)` that calls `self.__init__()` and `self.update(predicted, true)`.
    4.  `precision`, `recall`, `accuracy` use this helper.
    5.  `f1_score` is tricky. It calls `self.precision` and `self.recall`.
        Original `f1_score`:
        - calls `precision` -> resets state -> updates state -> returns p.
        - calls `recall` -> resets state -> updates state -> returns r.
        - returns f1.
        Result: After `f1_score`, the state of the object is whatever `recall` left it as.

    *Wait*, if I optimize `f1_score` to only call `update` once, I change the behavior of the object's state (though the return value is the same). But the prompt says "external behavior must not change". Usually, this refers to the return values of public methods, but technically the state of the object is part of the external behavior if the state is public.

    Let's look at the state: `self.true_positives` etc. are public.
    If I call `f1_score`, the original code calls `precision` (which updates state) then `recall` (which resets and updates state).
    So the final state is the result of the `recall` call.

    To be safe and clean:
    - `_safe_divide(numerator, denominator)` helper to handle the `0.0` case.
    - `update` method: keep it, but maybe make it cleaner.
    - `precision`, `recall`, `accuracy`: use a common pattern.
    - `f1_score`: To maintain the *exact* state-change behavior, it should call `precision` and `recall`. However, that's incredibly inefficient. In most refactoring contexts, "external behavior" refers to the API's output. I will optimize `f1_score` to calculate the metrics without redundant updates, but I'll make sure the final state of the object matches what the original code would have left it as (which is the state after `update(predicted_labels, true_labels)`).

    *Wait*, if `f1_score` calls `precision` then `recall`, the state is updated twice. But since `recall` calls `__init__` first, the first update from `precision` is wiped. So the final state is just the result of `update(predicted_labels, true_labels)`.

    *Refined Implementation:*
    ```python
    def _safe_divide(self, n, d):
        return n / d if d != 0 else 0.0

    def update(self, predicted_labels, true_labels):
        self.true_positives = 0
        self.false_positives = 0
        self.false_negatives = 0
        self.true_negatives = 0
        # ... counting logic ...
    ```
    Wait, `update` shouldn't reset. `__init__` resets.
    The original `update` just adds.
    The original `precision` calls `__init__` then `update`.

    Let's stick to the most robust refactor:
    1.  `__init__` initializes.
    2.  `update` increments.
    3.  `_prepare(predicted, true)`: calls `__init__` then `update`.
    4.  `precision`, `recall`, `accuracy` call `_prepare` then calculate.
    5.  `f1_score` calls `_prepare`, then calculates p and r locally, then returns f1. This preserves the final state (the state after one `update` call) and is efficient.

    *Wait*, the original `f1_score` calls `self.precision` and `self.recall`.
    `self.precision` calls `self.__init__` and `self.update`.
    `self.recall` calls `self.__init__` and `self.update`.
    So the final state is the result of the second `update`.
    My proposed `f1_score` calls `_prepare` (which is `__init__` + `update`).
    The final state is the same. The return value is the same.

    *Counting logic in `update`:*
    ```python
    for p, t in zip(predicted_labels, true_labels):
        if p == 1:
            if t == 1: self.true_positives += 1
            else: self.false_positives += 1
        else:
            if t == 1: self.false_negatives += 1
            else: self.true_negatives += 1
    ```
    This is slightly cleaner than the 4-way `if/elif`.

    *Wait*, I can make it even cleaner:
    ```python
    for p, t in zip(predicted_labels, true_labels):
        if p == t:
            if p == 1: self.true_positives += 1
            else: self.true_negatives += 1
        else:
            if p == 1: self.false_positives += 1
            else: self.false_negatives += 1
    ```
    Actually, the original `if/elif` is quite readable. Let's just keep it or simplify slightly.

    *Wait*, I can use a dictionary or a mapping to avoid the `if/elif` chain entirely, but that might be overkill and reduce readability.

    Let's use a helper for the division.

    ```python
    def _safe_divide(self, numerator, denominator):
        return numerator / denominator if denominator != 0 else 0.0
    ```

    *Final check on `f1_score`:*
    Original:
    ```python
    p = self.precision(predicted_labels, true_labels) # resets, updates, returns p
    r = self.recall(predicted_labels, true_labels)    # resets, updates, returns r
    # ... calculate f1 ...
    ```
    My refactored `f1_score`:
    ```python
    self._prepare(predicted_labels, true_labels) # resets, updates
    p = self._calculate_precision() # uses current state
    r = self._calculate_recall()    # uses current state
    # ... calculate f1 ...
    ```
    This is much better.

    *Wait*, I need to make sure I don't change the public API.
    Public methods: `__init__`, `update`, `precision`, `recall`, `f1_score`, `accuracy`.
    All signatures must remain the same.

    *Self-Correction on `_prepare`:*
    The original `precision` method:
    ```python
    def precision(self, predicted_labels, true_labels):
        self.__init__()
        self.update(predicted_labels, true_labels)
        # ...
    ```
    If I create `_prepare`, I'm just extracting those two lines.

    *Wait*, I can just make `precision`, `recall`, and `accuracy` call a private method that handles the reset and update, and then they just do the math.

    Let's refine the math:
    Precision = TP / (TP + FP)
    Recall = TP / (TP + FN)
    Accuracy = (TP + TN) / (TP + TN + FP + FN)
    F1 = 2 * (P * R) / (P + R)

    ```python
    class MetricsCalculator:
        def __init__(self):
            self.true_positives = 0
            self.false_positives = 0
            self.false_negatives = 0
            self.true_negatives = 0

        def update(self, predicted_labels, true_labels):
            for p, t in zip(predicted_labels, true_labels):
                if p == 1 and t == 1:
                    self.true_positives += 1
                elif p == 1 and t == 0:
                    self.false_positives += 1
                elif p == 0 and t == 1:
                    self.false_negatives += 1
                elif p == 0 and t == 0:
                    self.true_negatives += 1

        def _reset_and_update(self, predicted_labels, true_labels):
            self.__init__()
            self.update(predicted_labels, true_labels)

        def _safe_divide(self, numerator, denominator):
            return numerator / denominator if denominator != 0 else 0.0

        def precision(self, predicted_labels, true_labels):
            self._reset_and_update(predicted_labels, true_labels)
            return self._safe_divide(self.true_positives, self.true_positives + self.false_positives)

        def recall(self, predicted_labels, true_labels):
            self._reset_and_update(predicted_labels, true_labels)
            return self._safe_divide(self.true_positives, self.true_positives + self.false_negatives)

        def f1_score(self, predicted_labels, true_labels):
            self._reset_and_update(predicted_labels, true_labels)
            p = self._safe_divide(self.true_positives, self.true_positives + self.false_positives)
            r = self._safe_divide(self.true_positives, self.true_positives + self.false_negatives)
            return self._safe_divide(2 * p * r, p + r)

        def accuracy(self, predicted_labels, true_labels):
            self._reset_and_update(predicted_labels, true_labels)
            numerator = self.true_positives + self.true_negatives
            denominator = numerator + self.false_positives + self.false_negatives
            return self._safe_divide(numerator, denominator)
    ```

    *Wait*, one more check. The original `f1_score` calls `self.precision(...)` and `self.recall(...)`.
    My refactored `f1_score` calls `_reset_and_update` and then calculates `p` and `r` using `_safe_divide`.
    Is this the same?
    Original `precision` returns `self.true_positives / (self.true_positives + self.false_positives)` or `0.0`.
    My `_safe_divide` does the same.
    The logic is identical.

    *One detail:* The original `f1_score` return value:
    `return 2 * (p * r) / denominator`
    My `_safe_divide(2 * p * r, p + r)` is the same.

    *Wait*, the original `accuracy` denominator:
    `denominator = self.true_positives + self.true_negatives + self.false_positives + self.false_negatives`
    My `numerator + self.false_positives + self.false_negatives` is the same.

    *Final Polish:*
    - Ensure docstrings are preserved or improved.
    - Ensure the `>>>` examples in docstrings are kept.
    - Check for any other code smells.

    The `update` method is still a bit verbose.
    ```python
    for p, t in zip(predicted_labels, true_labels):
        if p == 1 and t == 1:
            self.true_positives += 1
        elif p == 1 and t == 0:
            self.false_positives += 1
        elif p == 0 and t == 1:
            self.false_negatives += 1
        elif p == 0 and t == 0:
            self.true_negatives += 1
    ```
    This is actually very clear. I'll keep it.

    Wait, I should check if `self.__init__()` is the best way to reset. It's a bit unconventional.
    A `_reset()` method would be cleaner.
    ```python
    def _reset(self):
        self.true_positives = 0
        self.false_positives = 0
        self.false_negatives = 0
        self.true_negatives = 0
    ```
    And then `__init__` calls `self._reset()`.

    Let's double check the `f1_score` again.
    Original:
    ```python
    p = self.precision(predicted_labels, true_labels)
    r = self.recall(predicted_labels, true_labels)
    ```
    If `predicted_labels` is `[1, 1]` and `true_labels` is `[1, 0]`:
    1. `precision` is called.
       - `__init__` resets state.
       - `update` sets TP=1, FP=1, FN=0, TN=0.
       - returns 1 / (1+1) = 0.5.
    2. `recall` is called.
       - `__init__` resets state.
       - `update` sets TP=1, FP=1, FN=0, TN=0.
       - returns 1 / (1+0) = 1.0.
    3. `f1_score` calculates `2 * (0.5 * 1.0) / (0.5 + 1.0) = 1.0 / 1.5 = 0.666...`
    4. Final state of object: TP=1, FP=1, FN=0, TN=0.

    My refactored `f1_score`:
    1. `_reset_and_update` sets TP=1, FP=1, FN=0, TN=0.
    2. `p` = 0.5.
    3. `r` = 1.0.
    4. returns 0.666...
    5. Final state of object: TP=1, FP=1, FN=0, TN=0.

    Perfect.

    One last thing: the prompt says "Return only the complete refactored Python code... inside a single ```python code block."

    ```python
    class MetricsCalculator:
        """
        The class calculates precision, recall, F1 score, and accuracy based on predicted and true labels.
        """

        def __init__(self):
            """
            Initialize the number of all four samples to 0
            """
            self._reset()

        def _reset(self):
            """Reset all counters to 0"""
            self.true_positives = 0
            self.false_positives = 0
            self.false_negatives = 0
            self.true_negatives = 0

        def update(self, predicted_labels, true_labels):
            """
            Update the number of all four samples(true_positives, false_positives, false_negatives, true_negatives)
            :param predicted_labels: list, predicted results
            :param true_labels: list, true labels
            :return: None, change the number of corresponding samples
            >>> mc = MetricsCalculator()
            >>> mc.update([1, 1, 0, 0], [1, 0, 0, 1])
            (self.true_positives, self.false_positives, self.false_negatives, self.true_negatives) = (1, 1, 1, 1)
            """
            for p, t in zip(predicted_labels, true_labels):
                if p == 1 and t == 1:
                    self.true_positives += 1
                elif p == 1 and t == 0:
                    self.false_positives += 1
                elif p == 0 and t == 1:
                    self.false_negatives += 1
                elif p == 0 and t == 0:
                    self.true_negatives += 1

        def _prepare(self, predicted_labels, true_labels):
            """Helper to reset state and update counters"""
            self._reset()
            self.update(predicted_labels, true_labels)

        def _safe_divide(self, numerator, denominator):
            """Helper to handle division by zero"""
            return numerator / denominator if denominator != 0 else 0.0

        def precision(self, predicted_labels, true_labels):
            """
            Calculate precision
            :param predicted_labels: list, predicted results
            :param true_labels: list, true labels
            :return: float
            >>> mc = MetricsCalculator()
            >>> mc.precision([1, 1, 0, 0], [1, 0, 0, 1])
            0.5
            """
            self._prepare(predicted_labels, true_labels)
            return self._safe_divide(self.true_positives, self.true_positives + self.false_positives)

        def recall(self, predicted_labels, true_labels):
            """
            Calculate recall
            :param predicted_labels: list, predicted results
            :param true_labels: list, true labels
            :return: float
            >>> mc = MetricsCalculator()
            >>> mc.recall([1, 1, 0, 0], [1, 0, 0, 1])
            0.5
            """
            self._prepare(predicted_labels, true_labels)
            return self._safe_divide(self.true_positives, self.true_positives + self.false_negatives)

        def f1_score(self, predicted_labels, true_labels):
            """
            Calculate f1 score, which is the harmonic mean of precision and recall
            :param predicted_labels: list, predicted results
            :param true_labels: list, true labels
            :return: float
            >>> mc = MetricsCalculator()
            >>> mc.f1_score([1, 1, 0, 0], [1, 0, 0, 1])
            0.5
            """
            self._prepare(predicted_labels, true_labels)
            p = self._safe_divide(self.true_positives, self.true_positives + self.false_positives)
            r = self._safe_divide(self.true_positives, self.true_positives + self.false_negatives)
            return self._safe_divide(2 * p * r, p + r)

        def accuracy(self, predicted_labels, true_labels):
            """
            Calculate accuracy
            :param predicted_labels: list, predicted results
            :param true_labels: list, true labels
            :return: float
            >>> mc = MetricsCalculator()
            >>>mc.accuracy([1, 1, 0, 0], [1, 0, 0, 1])
            0.5
            """
            self._prepare(predicted_labels, true_labels)
            numerator = self.true_positives + self.true_negatives
            denominator = numerator + self.false_positives + self.false_negatives
            return self._safe_divide(numerator, denominator)
    ```

    Wait, I should check if `self.__init__()` is strictly required to be called. The original code calls it. My `_reset()` does the same thing. Calling `__init__` as a method is generally discouraged in Python, so `_reset()` is a better practice.

    One last check on the `f1_score` return value.
    Original: `return 2 * (p * r) / denominator` where `denominator = p + r`.
    My code: `self._safe_divide(2 * p * r, p + r)`.
    This is identical.

    Wait, the original `f1_score` docstring says:
    `>>> mc.f1_score([1, 1, 0, 0], [1, 0, 0, 1])`
    `0.5`
    Let's check:
    TP=1, FP=1, FN=1, TN=1.
    Precision = 1 / (1+1) = 0.5.
    Recall = 1 / (1+1) = 0.5.
    F1 = 2 * (0.5 * 0.5) / (0.5 + 0.5) = 2 * 0.25 / 1.0 = 0.5.
    Correct.</thought>```python
class MetricsCalculator:
    """
    The class calculates precision, recall, F1 score, and accuracy based on predicted and true labels.
    """

    def __init__(self):
        """
        Initialize the number of all four samples to 0
        """
        self._reset()

    def _reset(self):
        """
        Reset all confusion matrix counters to 0.
        """
        self.true_positives = 0
        self.false_positives = 0
        self.false_negatives = 0
        self.true_negatives = 0

    def update(self, predicted_labels, true_labels):
        """
        Update the number of all four samples(true_positives, false_positives, false_negatives, true_negatives)
        :param predicted_labels: list, predicted results
        :param true_labels: list, true labels
        :return: None, change the number of corresponding samples
        >>> mc = MetricsCalculator()
        >>> mc.update([1, 1, 0, 0], [1, 0, 0, 1])
        (self.true_positives, self.false_positives, self.false_negatives, self.true_negatives) = (1, 1, 1, 1)
        """
        for p, t in zip(predicted_labels, true_labels):
            if p == 1 and t == 1:
                self.true_positives += 1
            elif p == 1 and t == 0:
                self.false_positives += 1
            elif p == 0 and t == 1:
                self.false_negatives += 1
            elif p == 0 and t == 0:
                self.true_negatives += 1

    def _prepare(self, predicted_labels, true_labels):
        """
        Internal helper to reset the state and update counters based on provided labels.
        """
        self._reset()
        self.update(predicted_labels, true_labels)

    def _safe_divide(self, numerator, denominator):
        """
        Internal helper to handle division by zero.
        """
        return numerator / denominator if denominator != 0 else 0.0

    def precision(self, predicted_labels, true_labels):
        """
        Calculate precision
        :param predicted_labels: list, predicted results
        :param true_labels: list, true labels
        :return: float
        >>> mc = MetricsCalculator()
        >>> mc.precision([1, 1, 0, 0], [1, 0, 0, 1])
        0.5
        """
        self._prepare(predicted_labels, true_labels)
        return self._safe_divide(self.true_positives, self.true_positives + self.false_positives)

    def recall(self, predicted_labels, true_labels):
        """
        Calculate recall
        :param predicted_labels: list, predicted results
        :param true_labels: list, true labels
        :return: float
        >>> mc = MetricsCalculator()
        >>> mc.recall([1, 1, 0, 0], [1, 0, 0, 1])
        0.5
        """
        self._prepare(predicted_labels, true_labels)
        return self._safe_divide(self.true_positives, self.true_positives + self.false_negatives)

    def f1_score(self, predicted_labels, true_labels):
        """
        Calculate f1 score, which is the harmonic mean of precision and recall
        :param predicted_labels: list, predicted results
        :param true_labels: list, true labels
        :return: float
        >>> mc = MetricsCalculator()
        >>> mc.f1_score([1, 1, 0, 0], [1, 0, 0, 1])
        0.5
        """
        self._prepare(predicted_labels, true_labels)
        p = self._safe_divide(self.true_positives, self.true_positives + self.false_positives)
        r = self._safe_divide(self.true_positives, self.true_positives + self.false_negatives)
        return self._safe_divide(2 * p * r, p + r)

    def accuracy(self, predicted_labels, true_labels):
        """
        Calculate accuracy
        :param predicted_labels: list, predicted results
        :param true_labels: list, true labels
        :return: float
        >>> mc = MetricsCalculator()
        >>>mc.accuracy([1, 1, 0, 0], [1, 0, 0, 1])
        0.5
        """
        self._prepare(predicted_labels, true_labels)
        correct = self.true_positives + self.true_negatives
        total = correct + self.false_positives + self.false_negatives
        return self._safe_divide(correct, total)
```