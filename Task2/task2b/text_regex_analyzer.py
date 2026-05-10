"""
Program purpose: regular expression text analysis functions for Task 2B.
Laboratory work: Control Work 1, Task 2B.
Program version: 1.0.
Developer: Alexand-p.
Development date: 10.05.2026.
"""

import re


VOWELS = "aeiouAEIOU"
CONSONANTS = "bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ"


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


def get_words(text: str) -> list[str]:
    """
    Gets all English words from text.

    Args:
        text: Source text.

    Returns:
        List of words.
    """
    return re.findall(r"\b[A-Za-z]+\b", text)


@log_function_call
def find_phone_numbers(text: str) -> list[str]:
    """
    Finds phone numbers with length 9 that start with 29.

    Args:
        text: Source text.

    Returns:
        List of matched phone numbers.
    """
    return re.findall(r"\b29\d{7}\b", text)


@log_function_call
def find_words_with_second_consonant_third_vowel(text: str) -> list[str]:
    """
    Finds words where the second letter is a consonant and the third letter is a vowel.

    Args:
        text: Source text.

    Returns:
        List of matched words.
    """
    words = get_words(text)
    result = []

    for word in words:
        if len(word) >= 3 and word[1] in CONSONANTS and word[2] in VOWELS:
            result.append(word)

    return result


@log_function_call
def count_words_ending_with_consonant(text: str) -> int:
    """
    Counts words that end with a consonant.

    Args:
        text: Source text.

    Returns:
        Number of words ending with a consonant.
    """
    words = get_words(text)
    return sum(1 for word in words if word[-1] in CONSONANTS)


@log_function_call
def get_average_word_length_rounded(text: str) -> int:
    """
    Calculates rounded average word length.

    Args:
        text: Source text.

    Returns:
        Rounded average word length.
    """
    words = get_words(text)

    if not words:
        return 0

    total_length = sum(len(word) for word in words)
    return round(total_length / len(words))


@log_function_call
def get_words_with_length(text: str, length: int) -> list[str]:
    """
    Gets words with a selected length.

    Args:
        text: Source text.
        length: Required word length.

    Returns:
        List of words with the required length.
    """
    words = get_words(text)
    return [word for word in words if len(word) == length]


@log_function_call
def get_each_seventh_word(text: str) -> list[str]:
    """
    Gets each seventh word from text.

    Args:
        text: Source text.

    Returns:
        List of each seventh word.
    """
    words = get_words(text)
    return [word for index, word in enumerate(words, start=1) if index % 7 == 0]


@log_function_call
def count_sentences(text: str) -> int:
    """
    Counts all sentences.

    Args:
        text: Source text.

    Returns:
        Number of sentences.
    """
    sentences = re.findall(r"[^.!?]+[.!?]", text)
    return len(sentences)


@log_function_call
def count_sentence_types(text: str) -> dict[str, int]:
    """
    Counts declarative, interrogative and imperative sentences.

    Args:
        text: Source text.

    Returns:
        Dictionary with sentence type counts.
    """
    declarative = len(re.findall(r"[^.!?]+\.", text))
    interrogative = len(re.findall(r"[^.!?]+\?", text))
    imperative = len(re.findall(r"[^.!?]+!", text))

    return {
        "Declarative": declarative,
        "Interrogative": interrogative,
        "Imperative": imperative,
    }


@log_function_call
def get_average_sentence_length(text: str) -> float:
    """
    Calculates average sentence length in characters.
    Only word characters are counted, punctuation and spaces are ignored.

    Args:
        text: Source text.

    Returns:
        Average sentence length in characters.
    """
    sentences = re.findall(r"[^.!?]+[.!?]", text)

    if not sentences:
        return 0.0

    sentence_lengths = []

    for sentence in sentences:
        words = get_words(sentence)
        characters_count = sum(len(word) for word in words)
        sentence_lengths.append(characters_count)

    return sum(sentence_lengths) / len(sentence_lengths)


@log_function_call
def get_average_word_length(text: str) -> float:
    """
    Calculates average word length.

    Args:
        text: Source text.

    Returns:
        Average word length.
    """
    words = get_words(text)

    if not words:
        return 0.0

    return sum(len(word) for word in words) / len(words)


@log_function_call
def count_smileys(text: str) -> int:
    """
    Counts smileys according to the task rules.

    A smiley starts with ':' or ';', may contain any number of '-' symbols,
    and ends with one or more equal brackets from (), [], for example ':---((('.

    Args:
        text: Source text.

    Returns:
        Number of smileys.
    """
    pattern = r"[:;]-*(?:\(+|\)+|\[+|\]+)"
    return len(re.findall(pattern, text))