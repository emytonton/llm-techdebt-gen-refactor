```python
class WeatherSystem:
    """
    This is a class representing a weather system that provides functionality to query weather information for a specific city and convert temperature units between Celsius and Fahrenheit.
    """

    def __init__(self, city) -> None:
        """
        Initialize the weather system with a city name.
        """
        self.temperature = None
        self.weather = None
        self.city = city

    def query(self, weather_list, tmp_units='celsius'):
        """
        Query the weather system for the weather and temperature of the city, and convert the temperature units based on the input parameter.
        :param weather_list: a dictionary of weather information for different cities, dict.
        :param tmp_units: the temperature units to convert to, str.
        :return: the temperature and weather of the city, tuple.
        >>> weatherSystem = WeatherSystem('New York')
        >>> weather_list = {'New York': {'weather': 'sunny','temperature': 27,'temperature units': 'celsius'},'Beijing': {'weather': 'cloudy','temperature': 23,'temperature units': 'celsius'}}
        >>> weatherSystem.query(weather_list)
        (27, 'sunny')
        """
        if self.city not in weather_list:
            return (None, None)
        
        city_data = weather_list[self.city]
        original_temp = city_data['temperature']
        original_units = city_data['temperature units']
        self.weather = city_data['weather']
        
        self.temperature = self._convert_temperature(original_temp, original_units, tmp_units)
        
        return (self.temperature, self.weather)

    def set_city(self, city):
        """
        Set the city of the weather system.
        :param city: the city to set, str.
        :return: None
        >>> weatherSystem = WeatherSystem('New York')
        >>> weatherSystem.set_city('Beijing')
        >>> weatherSystem.city
        'Beijing'
        """
        self.city = city

    def celsius_to_fahrenheit(self):
        """
        Convert the temperature from Celsius to Fahrenheit.
        :return: the temperature in Fahrenheit, float.
        >>> weatherSystem = WeatherSystem('New York')
        >>> weatherSystem.temperature = 27
        >>> weatherSystem.celsius_to_fahrenheit()
        80.6
        """
        return self._celsius_to_fahrenheit(self.temperature)

    def fahrenheit_to_celsius(self):
        """
        Convert the temperature from Fahrenheit to Celsius.
        :return: the temperature in Celsius, float.
        >>> weatherSystem = WeatherSystem('New York')
        >>> weatherSystem.temperature = 80.6
        >>> weatherSystem.fahrenheit_to_celsius()
        26.999999999999996
        """
        return self._fahrenheit_to_celsius(self.temperature)

    @staticmethod
    def _celsius_to_fahrenheit(celsius):
        return celsius * 9/5 + 32

    @staticmethod
    def _fahrenheit_to_celsius(fahrenheit):
        return (fahrenheit - 32) * 5/9

    @staticmethod
    def _convert_temperature(temp, from_unit, to_unit):
        if from_unit == to_unit:
            return temp
        if from_unit == 'celsius' and to_unit == 'fahrenheit':
            return WeatherSystem._celsius_to_fahrenheit(temp)
        if from_unit == 'fahrenheit' and to_unit == 'celsius':
            return WeatherSystem._fahrenheit_to_celsius(temp)
        return temp
```