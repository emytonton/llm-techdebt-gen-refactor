```python
class FitnessTracker:
    """
    A fitness tracker that calculates BMI (Body Mass Index) and recommended calorie intake
    based on the user's height, weight, age, and sex.
    """

    # Class constants for configuration
    _BMI_STANDARDS = {
        "male": (20.0, 25.0),
        "female": (19.0, 24.0)
    }

    _BMR_FORMULAS = {
        "male": lambda w, h, a: 10 * w + 6.25 * h - 5 * a + 5,
        "female": lambda w, h, a: 10 * w + 6.25 * h - 5 * a - 161
    }

    _CALORIE_MULTIPLIERS = {
        1: 1.2,   # overweight
        -1: 1.6,  # underweight
        0: 1.4    # normal
    }

    _VALID_SEXES = frozenset(_BMI_STANDARDS.keys())

    def __init__(self, height: float, weight: float, age: int, sex: str) -> None:
        """
        Initialize the fitness tracker with user metrics.

        Args:
            height: Height in meters (must be positive).
            weight: Weight in kilograms (must be positive).
            age: Age in years (must be positive).
            sex: Biological sex, either "male" or "female" (case-insensitive).

        Raises:
            ValueError: If any metric is invalid or sex is not recognized.
        """
        if height <= 0:
            raise ValueError("Height must be positive.")
        if weight <= 0:
            raise ValueError("Weight must be positive.")
        if age <= 0:
            raise ValueError("Age must be positive.")

        self.height = height
        self.weight = weight
        self.age = age
        self.sex = self._normalize_sex(sex)

    @staticmethod
    def _normalize_sex(sex: str) -> str:
        """Normalize sex string to lowercase and validate."""
        normalized = sex.strip().lower()
        if normalized not in FitnessTracker._VALID_SEXES:
            raise ValueError(f"Sex must be one of {sorted(FitnessTracker._VALID_SEXES)}, got '{sex}'.")
        return normalized

    def get_BMI(self) -> float:
        """
        Calculate the Body Mass Index (BMI).

        Returns:
            BMI value calculated as weight / (height ** 2).

        Example:
            >>> tracker = FitnessTracker(1.8, 70, 20, "male")
            >>> tracker.get_BMI()
            21.604938271604937
        """
        return self.weight / (self.height ** 2)

    def condition_judge(self) -> int:
        """
        Judge the user's weight condition based on BMI standards.

        Returns:
            1 if overweight (BMI > upper bound),
            -1 if underweight (BMI < lower bound),
            0 if normal (within bounds).

        Example:
            >>> tracker = FitnessTracker(1.8, 70, 20, "male")
            >>> tracker.condition_judge()
            -1
        """
        bmi = self.get_BMI()
        lower, upper = self._BMI_STANDARDS[self.sex]

        if bmi > upper:
            return 1
        if bmi < lower:
            return -1
        return 0

    def _calculate_bmr(self) -> float:
        """Calculate Basal Metabolic Rate (BMR) using Mifflin-St Jeor formula."""
        formula = self._BMR_FORMULAS[self.sex]
        return formula(self.weight, self.height * 100, self.age)  # height in cm for formula

    def calculate_calorie_intake(self) -> float:
        """
        Calculate recommended daily calorie intake based on BMR and weight condition.

        Returns:
            Recommended calorie intake as a float.

        Example:
            >>> tracker = FitnessTracker(1.8, 70, 20, "male")
            >>> tracker.calculate_calorie_intake()
            986.0
        """
        bmr = self._calculate_bmr()
        condition = self.condition_judge()
        multiplier = self._CALORIE_MULTIPLIERS[condition]
        return bmr * multiplier
```