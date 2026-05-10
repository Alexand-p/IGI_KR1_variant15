"""
Program purpose: build a square inscribed in a circle of radius R.
Laboratory work: Control Work 1, Task 4.
Program version: 1.0.
Developer: Alexand-p.
Development date: 10.05.2026.
"""

from FigureColor import FigureColor
from InscribedSquare import InscribedSquare


def read_positive_float(prompt: str) -> float:
    """
    Reads a positive float value from keyboard.

    Args:
        prompt: Text shown to the user.

    Returns:
        Positive float number.
    """
    while True:
        try:
            value = float(input(prompt).replace(",", "."))

            if value <= 0:
                print("Input error: value must be greater than zero.")
                continue

            return value

        except ValueError:
            print("Input error: enter a valid number.")


def read_color() -> FigureColor:
    """
    Reads and validates color.

    Returns:
        FigureColor object.
    """
    while True:
        try:
            print("Available colors: red, green, blue, yellow, black, orange, purple, cyan, magenta")
            color = input("Enter square color: ")
            return FigureColor(color)

        except ValueError as error:
            print(error)


def run_task() -> None:
    """
    Runs Task 4 business logic.
    """
    print("=" * 70)
    print("CONTROL WORK 1. TASK 4. VARIANT 15")
    print("Build a square inscribed in a circle of radius R.")
    print("=" * 70)

    radius = read_positive_float("Enter circle radius R: ")
    color = read_color()

    square = InscribedSquare(radius, color)

    print("-" * 70)
    print(f"Circle radius R: {radius}")
    print(f"Square side: {square.calculate_side():.2f}")
    print(f"Square area: {square.calculate_area():.2f}")
    print("Image file: inscribed_square.png")
    print("-" * 70)

    square.draw()


def ask_repeat() -> bool:
    """
    Asks user whether to repeat program execution.

    Returns:
        True if user wants to repeat, otherwise False.
    """
    while True:
        answer = input("Repeat program? (y/n): ").strip().lower()

        if answer == "y":
            return True

        if answer == "n":
            return False

        print("Input error: enter 'y' or 'n'.")


def main() -> None:
    """
    Main program entry point.
    """
    while True:
        try:
            run_task()

            if not ask_repeat():
                print("Program finished.")
                break

        except KeyboardInterrupt:
            print("\nProgram stopped.")
            break


if __name__ == "__main__":
    main()