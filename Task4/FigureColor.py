"""
Program purpose: color class for geometric figures.
Laboratory work: Control Work 1, Task 4.
Program version: 1.0.
Developer: Alexand-p.
Development date: 10.05.2026.
"""


class FigureColor:
    """
    Class for storing and validating figure color.
    """

    AVAILABLE_COLORS = {
        "red",
        "green",
        "blue",
        "yellow",
        "black",
        "orange",
        "purple",
        "cyan",
        "magenta",
    }

    def __init__(self, color: str):
        """
        Initializes figure color.

        Args:
            color: Figure color.
        """
        self.color = color

    @property
    def color(self) -> str:
        """
        Gets figure color.

        Returns:
            Color name.
        """
        return self.__color

    @color.setter
    def color(self, color: str) -> None:
        """
        Sets and validates figure color.

        Args:
            color: Color name.
        """
        normalized_color = color.strip().lower()

        if normalized_color not in self.AVAILABLE_COLORS:
            raise ValueError(
                f"Unsupported color '{color}'. "
                f"Available colors: {', '.join(sorted(self.AVAILABLE_COLORS))}"
            )

        self.__color = normalized_color