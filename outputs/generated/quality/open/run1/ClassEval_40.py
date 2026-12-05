class FitnessTracker:
    """
    This is a class as fitness tracker that implements to calculate BMI (Body Mass Index) 
    and calorie intake based on the user's height, weight, age, and sex.
    """

    def __init__(self, height, weight, age, sex) -> None:
        """
        Initialize the class with height, weight, age, and sex, and calculate the 
        BMI standard based on sex, and male is 20-25, female is 19-24.
        """
        self.height = height
        self.weight = weight
        self.age = age
        self.sex = sex
        self.BMI_std = [
            {"male": [20, 25]},
            {"female": [19, 24]}
        ]

    def get_BMI(self):
        """
        Calculate the BMI based on the height and weight.
        :return: BMI, which is the weight divide by the square of height, float.
        >>> fitnessTracker = FitnessTracker(1.8, 70, 20, "male")
        >>> fitnessTracker.get_BMI()
        21.604938271604937
        """
        return self.weight / (self.height ** 2)

    def condition_judge(self):
        """
        Judge the condition of the user based on the BMI standard.
        :return: 1 if the user is too fat, -1 if the user is too thin, 0 if the user is normal, int.
        >>> fitnessTracker = FitnessTracker(1.8, 70, 20, "male")
        >>> fitnessTracker.condition_judge()
        -1
        """
        bmi = self.get_BMI()
        
        # Extract the range for the specific sex from the BMI_std list
        for std in self.BMI_std:
            if self.sex in std:
                lower, upper = std[self.sex]
                if bmi < lower:
                    return -1
                if bmi > upper:
                    return 1
                return 0
        return 0

    def calculate_calorie_intake(self):
        """
        Calculate the calorie intake based on the user's condition and BMR (Basal Metabolic Rate).
        BMR is calculated based on the user's height, weight, age, and sex:
        male: 10 * self.weight + 6.25 * self.height - 5 * self.age + 5
        female: 10 * self.weight + 6.25 * self.height - 5 * self.age - 161
        
        The calorie intake is calculated based on the BMR and the user's condition:
        if the user is too fat (1), the calorie intake is BMR * 1.2
        if the user is too thin (-1), the calorie intake is BMR * 1.6
        if the user is normal (0), the calorie intake is BMR * 1.4.
        
        :return: calorie intake, float.
        >>> fitnessTracker = FitnessTracker(1.8, 70, 20, "male")
        >>> fitnessTracker.calculate_calorie_intake()
        986.0
        """
        # Calculate BMR based on sex
        if self.sex == "male":
            bmr = 10 * self.weight + 6.25 * self.height - 5 * self.age + 5
        else:
            bmr = 10 * self.weight + 6.25 * self.height - 5 * self.age - 161

        # Determine multiplier based on condition
        condition = self.condition_judge()
        multipliers = {
            1: 1.2,   # too fat
            -1: 1.6,  # too thin
            0: 1.4    # normal
        }
        
        multiplier = multipliers.get(condition, 1.4)
        return bmr * multiplier
