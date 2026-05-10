"""
Program purpose: input utility functions for Task 2A.
Laboratory work: Control Work 1, Task 2A.
Program version: 1.0.
Developer: Alexand-p.
Development date: 10.05.2026.
"""


def read_non_empty_string(prompt: str) -> str:
    """
    Reads a non-empty string from keyboard.

    Args:
        prompt: Text shown to the user.

    Returns:
        User input as a non-empty string.
    """
    while True:
        try:
            user_input = input(prompt).strip()

            if not user_input:
                print("Input error: the string must not be empty.")
                continue

            return user_input

        except KeyboardInterrupt:
            print("\nProgram was interrupted by user.")
            raise