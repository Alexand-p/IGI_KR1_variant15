"""
Program purpose: class for a square inscribed in a circle.
Laboratory work: Control Work 1, Task 4.
Program version: 1.0.
Developer: Alexand-p.
Development date: 10.05.2026.
"""

import math
import matplotlib.pyplot as plt

from GeometricFigure import GeometricFigure
from FigureColor import FigureColor


class InscribedSquare(GeometricFigure):
    """
    Class for a square inscribed in a circle of radius R.
    """

    def __init__(self, radius: float, color: FigureColor):
        """
        Initializes square inscribed in a circle.

        Args:
            radius: Circle radius.
            color: Square color.
        """
        if radius <= 0:
            raise ValueError("Radius must be greater than zero.")

        self.radius = radius
        self.color = color

    def calculate_side(self) -> float:
        """
        Calculates side of the square.

        For a square inscribed in a circle:
        diagonal = 2R
        side = diagonal / sqrt(2) = R * sqrt(2)

        Returns:
            Square side.
        """
        return self.radius * math.sqrt(2)

    def calculate_area(self) -> float:
        """
        Calculates square area.

        For a square inscribed in a circle:
        S = side^2 = 2R^2

        Returns:
            Square area.
        """
        return 2 * self.radius ** 2

    def get_vertices(self) -> list[tuple[float, float]]:
        """
        Gets square vertices.

        Returns:
            List of square vertices.
        """
        r = self.radius

        return [
            (r / math.sqrt(2), r / math.sqrt(2)),
            (-r / math.sqrt(2), r / math.sqrt(2)),
            (-r / math.sqrt(2), -r / math.sqrt(2)),
            (r / math.sqrt(2), -r / math.sqrt(2)),
            (r / math.sqrt(2), r / math.sqrt(2)),
        ]

    def draw(self) -> None:
        """
        Draws circle and inscribed square.
        """
        vertices = self.get_vertices()
        x_values = [point[0] for point in vertices]
        y_values = [point[1] for point in vertices]

        circle = plt.Circle(
            (0, 0),
            self.radius,
            fill=False,
            color="black",
            linewidth=2,
            label="Circle",
        )

        figure, axes = plt.subplots()
        axes.add_patch(circle)

        axes.plot(
            x_values,
            y_values,
            color=self.color.color,
            linewidth=2,
            marker="o",
            label="Inscribed square",
        )

        axes.axhline(0, color="gray", linewidth=0.5)
        axes.axvline(0, color="gray", linewidth=0.5)

        limit = self.radius * 1.3
        axes.set_xlim(-limit, limit)
        axes.set_ylim(-limit, limit)
        axes.set_aspect("equal", adjustable="box")
        axes.grid(True)
        axes.legend()

        plt.title(
            f"Square inscribed in a circle\n"
            f"Radius R = {self.radius}, side = {self.calculate_side():.2f}, "
            f"area = {self.calculate_area():.2f}"
        )

        plt.savefig("inscribed_square.png", dpi=300, bbox_inches="tight")
        plt.show()