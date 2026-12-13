import math
from shape import Shape


class Circle(Shape):
    """Represents a circle defined by a center (x, y) and a radius."""

    def __init__(self, x: float = 0, y: float = 0, radius: float = 1) -> None:
        super().__init__(x, y)
        self.radius = radius

    @property
    def radius(self) -> float:
        return self._radius

    @radius.setter
    def radius(self, value: float | int) -> None:
        valid_val = self._validate_number(value, "radius")
        if valid_val <= 0:
            raise ValueError("Radius must be positive.")
        self._radius = valid_val

    @property
    def area(self) -> float:
        return math.pi * (self.radius ** 2)

    @property
    def perimeter(self) -> float:
        return 2 * math.pi * self.radius

    def is_unit_circle(self) -> bool:
        """Checks if the circle is a unit circle (radius == 1 and center at (0, 0))."""
        return math.isclose(self.radius, 1.0) and math.isclose(self.x, 0.0) and math.isclose(self.y, 0.0)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Circle):
            return False
        return math.isclose(self.radius, other.radius)

    def __repr__(self) -> str:
        return f"Circle(x={self.x}, y={self.y}, radius={self.radius})"

    def __str__(self) -> str:
        return f"Circle at ({self.x}, {self.y}) with radius {self.radius}"