import time

class Thermostat:
    """
    The class manages temperature control, including setting and retrieving the target temperature, 
    adjusting the mode, and simulating temperature operation.
    """

    def __init__(self, current_temperature, target_temperature, mode):
        """
        Initialize instances of the Thermostat class.
        :param current_temperature: float
        :param target_temperature: float
        :param mode: str, the work mode ('heat' or 'cool')
        """
        self.current_temperature = current_temperature
        self.target_temperature = target_temperature
        self.mode = mode

    def get_target_temperature(self):
        """
        Get the target temperature of an instance of the Thermostat class.
        :return: float
        """
        return self.target_temperature

    def set_target_temperature(self, temperature):
        """
        Set the target temperature.
        :param temperature: float, the target temperature
        """
        self.target_temperature = temperature

    def get_mode(self):
        """
        Get the current work mode.
        :return: str, working mode ('heat' or 'cool')
        """
        return self.mode

    def set_mode(self, mode):
        """
        Set the current work mode.
        :param mode: str, working mode ('heat' or 'cool')
        """
        self.mode = mode

    def _determine_correct_mode(self):
        """
        Helper method to determine the mode based on current and target temperatures.
        :return: str, 'heat' if current < target, else 'cool'
        """
        return 'heat' if self.current_temperature < self.target_temperature else 'cool'

    def auto_set_mode(self):
        """
        Automatically set the operating mode by comparing the current temperature 
        and target temperature.
        """
        self.mode = self._determine_correct_mode()

    def auto_check_conflict(self):
        """
        Check if there is a conflict between the operating mode and the temperature relationship.
        If a conflict exists, the mode is adjusted automatically.
        :return: True if no conflict existed, False if the mode was adjusted.
        """
        expected_mode = self._determine_correct_mode()
        if self.mode != expected_mode:
            self.mode = expected_mode
            return False
        return True

    def simulate_operation(self):
        """
        Simulate the operation of the Thermostat. It sets the mode and adjusts the 
        current temperature until the target temperature is reached.
        :return: int, the time (steps) it took to complete the simulation.
        """
        self.auto_set_mode()
        time_elapsed = 0
        
        # Determine direction of temperature change
        step = 1.0 if self.mode == 'heat' else -1.0
        
        while self.current_temperature != self.target_temperature:
            time_elapsed += 1
            self.current_temperature += step
            
            # Clamp current_temperature to target_temperature to prevent overshoot
            if (step > 0 and self.current_temperature > self.target_temperature) or \
               (step < 0 and self.current_temperature < self.target_temperature):
                self.current_temperature = self.target_temperature
                
        return time_elapsed
