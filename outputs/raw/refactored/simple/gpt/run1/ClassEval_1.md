```python
import math
from typing import Union

Number = Union[int, float]


class AreaCalculator:
    """
    Calculator for geometric areas of various shapes.

    The calculator is initialized with a default radius used by shapes that
    require a single radius (circle, sphere, cylinder, sector). Shapes requiring
    additional or different dimensions (e.g., annulus, cylinder height) accept
    them as method parameters.
    """

    def __init__(self, radius: Number) -> None:
        """
        Initialize the calculator with a default radius.

        :param radius: Non-negative radius used by circle, sphere, cylinder, and sector calculations.
        :raises ValueError: If radius is negative.
        """
        if radius < 0:
            raise ValueError("Radius must be non-negative")
        self._radius: float = float(radius)

    # --------------------------------------------------------------------- #
    # Public API (signatures unchanged)
    # --------------------------------------------------------------------- #
    def calculate_circle_area(self) -> float:
        """
        Calculate the area of a circle using the default radius.

        :return: Area of the circle.
        >>> AreaCalculator(2).calculate_circle_area()
        12.566370614359172
        """
        return self._circle_area(self._radius)

    def calculate_sphere_area(self) -> float:
        """
        Calculate the surface area of a sphere using the default radius.

        :return: Surface area of the sphere.
        >>> AreaCalculator(2).calculate_sphere_area()
        50.26548245743669
        """
        return self._sphere_area(self._radius)

    def calculate_cylinder_area(self, height: Number) -> float:
        """
        Calculate the total surface area of a cylinder.

        :param height: Non-negative height of the cylinder.
        :return: Total surface area of the cylinder.
        :raises ValueError: If height is negative.
        >>> AreaCalculator(2).calculate_cylinder_area(3)
        62.83185307179586
        """
        self._validate_non_negative(height, "Height")
        return self._cylinder_area(self._radius, float(height))

    def calculate_sector_area(self, angle: Number) -> float:
        """
        Calculate the area of a circular sector.

        :param angle: Central angle in radians (non-negative).
        :return: Area of the sector.
        :raises ValueError: If angle is negative.
        >>> AreaCalculator(2).calculate_sector_area(math.pi)
        6.283185307179586
        """
        self._validate_non_negative(angle, "Angle")
        return self._sector_area(self._radius, float(angle))

    def calculate_annulus_area(self, inner_radius: Number, outer_radius: Number) -> float:
        """
        Calculate the area of an annulus (ring).

        :param inner_radius: Non-negative inner radius.
        :param outer_radius: Non-negative outer radius (must be >= inner_radius).
        :return: Area of the annulus.
        :raises ValueError: If radii are negative or inner_radius > outer_radius.
        >>> AreaCalculator(2).calculate_annulus_area(2, 3)
        15.707963267948966
        """
        self._validate_non_negative(inner_radius, "Inner radius")
        self._validate_non_negative(outer_radius, "Outer radius")
        if inner_radius > outer_radius:
            raise ValueError("Inner radius must not exceed outer radius")
        return self._annulus_area(float(inner_radius), float(outer_radius))

    # --------------------------------------------------------------------- #
    # Private helpers – pure functions, easy to test and reuse
    # --------------------------------------------------------------------- #
    @staticmethod
    def _circle_area(radius: float) -> float:
        return math.pi * radius ** 2

    @staticmethod
    def _sphere_area(radius: float) -> float:
        return 4 * math.pi * radius ** 2

    @staticmethod
    def _cylinder_area(radius: float, height: float) -> float:
        # 2πr(r + h) = 2πr² + 2πrh (two bases + lateral surface)
        return 2 * math.pi * radius * (radius + height)

    @staticmethod
    def _sector_area(radius: float, angle: float) -> float:
        return 0.5 * radius ** 2 * angle

    @staticmethod
    def _annulus_area(inner_radius: float, outer_radius: float) -> float:
        return math.pi * (outer_radius ** 2 - inner_radius ** 2)

    @staticmethod
    def _validate_non_negative(value: Number, name: str) -> None:
        if value < 0:
            raise ValueError(f"{name} must be non-negative")
```