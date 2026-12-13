from abc import ABC, abstractmethod


class Shape(ABC):
    """Abstract base class representing a geometric shape in 2D space."""

    def __init__(self, x: float = 0, y: float = 0) -> None:
        self.x = x
        self.y = y

    @staticmethod
    def _validate_number(value: float | int, name: str) -> float:
        """Validates that a value is an int or float (and not a bool)."""
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError(f"{name} must be a number, not {type(value).__name__}")
        return float(value)

    @property
    def x(self) -> float:
        return self._x

    @x.setter
    def x(self, value: float | int) -> None:
        self._x = self._validate_number(value, "x")

    @property
    def y(self) -> float:
        return self._y

    @y.setter
    def y(self, value: float | int) -> None:
        self._y = self._validate_number(value, "y")

    @property
    @abstractmethod
    def area(self) -> float:
        """Read-only property for the shape's area."""
        pass

    @property
    @abstractmethod
    def perimeter(self) -> float:
        """Read-only property for the shape's perimeter."""
        pass

    def translate(self, dx: float | int, dy: float | int) -> None:
        """Moves the shape's center by dx and dy."""
        self.x += self._validate_number(dx, "dx")
        self.y += self._validate_number(dy, "dy")

    # Comparison operators based on area
    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Shape):
            return NotImplemented
        return self.area < other.area

    def __le__(self, other: object) -> bool:
        if not isinstance(other, Shape):
            return NotImplemented
        return self.area <= other.area

    def __gt__(self, other: object) -> bool:
        if not isinstance(other, Shape):
            return NotImplemented
        return self.area > other.area

    def __ge__(self, other: object) -> bool:
        if not isinstance(other, Shape):
            return NotImplemented
        return self.area >= other.area