"""
Program purpose: count words that start with a lowercase English consonant.
Laboratory work: Control Work 1, Task 2A.
Program version: 1.0.
Developer: Alexand-p.
Development date: 10.05.2026.
"""

from input_utils import read_non_empty_string
from text_analyzer import count_words_started_with_lowercase_consonant


def run_task() -> None:
    """
    Runs Task 2A business logic.
    """
    print("=" * 60)
    print("CONTROL WORK 1. TASK 2A. VARIANT 15")
    print("Count words that start with a lowercase English consonant.")
    print("=" * 60)

    text = read_non_empty_string("Enter a string: ")
    result = count_words_started_with_lowercase_consonant(text)

    print("-" * 60)
    print(f"Source text: {text}")
    print(f"Result: {result}")
    print("-" * 60)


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