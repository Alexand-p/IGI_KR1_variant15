"""
Program purpose: text analysis functions for Task 2A.
Laboratory work: Control Work 1, Task 2A.
Program version: 1.0.
Developer: Alexand-p.
Development date: 10.05.2026.
"""


LOWERCASE_CONSONANTS = "bcdfghjklmnpqrstvwxyz"


def log_function_call(function):
    """
    Decorator that logs function calls.

    Args:
        function: Function to decorate.

    Returns:
        Wrapped function.
    """
    def wrapper(*args, **kwargs):
        print(f"[LOG] Function '{function.__name__}' is called.")
        return function(*args, **kwargs)

    return wrapper


def is_word_started_with_lowercase_consonant(word: str) -> bool:
    """
    Checks whether a word starts with a lowercase English consonant.

    Args:
        word: Word to check.

    Returns:
        True if the word starts with a lowercase consonant, otherwise False.
    """
    if not word:
        return False

    first_character = word[0]
    return first_character in LOWERCASE_CONSONANTS


@log_function_call
def count_words_started_with_lowercase_consonant(text: str) -> int:
    """
    Counts words that start with a lowercase English consonant.

    Args:
        text: Source text.

    Returns:
        Number of words that start with lowercase consonants.
    """
    words = text.split()
    count = 0

    for word in words:
        cleaned_word = word.strip(".,!?;:\"'()[]{}<>")

        if is_word_started_with_lowercase_consonant(cleaned_word):
            count += 1

    return count