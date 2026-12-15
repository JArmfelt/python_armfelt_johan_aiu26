import math
from shape import Shape


class Rectangle(Shape):
    """Represents a rectangle defined by a center (x, y), width, and height."""

    def __init__(self, x: float = 0, y: float = 0, width: float = 1, height: float = 1) -> None:
        super().__init__(x, y)
        self.width = width
        self.height = height

    @property
    def width(self) -> float:
        return self._width

    @width.setter
    def width(self, value: float | int) -> None:
        valid_val = self._validate_number(value, "width")
        if valid_val <= 0:
            raise ValueError("Width must be positive.")
        self._width = valid_val

    @property
    def height(self) -> float:
        return self._height

    @height.setter
    def height(self, value: float | int) -> None:
        valid_val = self._validate_number(value, "height")
        if valid_val <= 0:
            raise ValueError("Height must be positive.")
        self._height = valid_val

    @property
    def area(self) -> float:
        """Read-only property for the rectangle's area."""
        return self.width * self.height

    @property
    def perimeter(self) -> float:
        """Read-only property for the rectangle's perimeter."""
        return 2 * (self.width + self.height)

    def is_square(self) -> bool:
        """Checks whether the rectangle is a square."""
        return math.isclose(self.width, self.height)

    def __eq__(self, other: object) -> bool:
        """Checks if two rectangles have the same dimensions."""
        if not isinstance(other, Rectangle):
            return False
        return math.isclose(self.width, other.width) and math.isclose(self.height, other.height)

    def __repr__(self) -> str:
        return f"Rectangle(x={self.x}, y={self.y}, width={self.width}, height={self.height})"

    def __str__(self) -> str:
        return f"Rectangle at ({self.x}, {self.y}) with width {self.width} and height {self.height}"