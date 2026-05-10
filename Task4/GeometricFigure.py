"""
Program purpose: abstract base class for geometric figures.
Laboratory work: Control Work 1, Task 4.
Program version: 1.0.
Developer: Alexand-p.
Development date: 10.05.2026.
"""

from abc import ABC, abstractmethod


class GeometricFigure(ABC):
    """
    Abstract base class for geometric figures.
    """

    @abstractmethod
    def calculate_area(self) -> float:
        """
        Calculates figure area.

        Returns:
            Figure area.
        """
        pass

    @abstractmethod
    def draw(self) -> None:
        """
        Draws the figure.
        """
        pass