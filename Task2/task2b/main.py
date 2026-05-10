"""
Program purpose: analyze text from file using regular expressions.
Laboratory work: Control Work 1, Task 2B.
Program version: 1.0.
Developer: Alexand-p.
Development date: 10.05.2026.
"""

from file_utils import read_text_from_file, write_text_to_file, create_zip_archive
from text_regex_analyzer import (
    find_phone_numbers,
    find_words_with_second_consonant_third_vowel,
    count_words_ending_with_consonant,
    get_average_word_length_rounded,
    get_words_with_length,
    get_each_seventh_word,
    count_sentences,
    count_sentence_types,
    get_average_sentence_length,
    get_average_word_length,
    count_smileys,
)


INPUT_FILE = "input.txt"
RESULT_FILE = "result.txt"
ARCHIVE_FILE = "result.zip"


def build_report(text: str, archive_info: list[str] | None = None) -> str:
    """
    Builds result report text.

    Args:
        text: Source text.
        archive_info: Information about files in ZIP archive.

    Returns:
        Report text.
    """
    phone_numbers = find_phone_numbers(text)
    special_words = find_words_with_second_consonant_third_vowel(text)
    consonant_end_count = count_words_ending_with_consonant(text)
    average_word_length_rounded = get_average_word_length_rounded(text)
    words_with_average_length = get_words_with_length(text, average_word_length_rounded)
    each_seventh_word = get_each_seventh_word(text)

    sentence_count = count_sentences(text)
    sentence_types = count_sentence_types(text)
    average_sentence_length = get_average_sentence_length(text)
    average_word_length = get_average_word_length(text)
    smiley_count = count_smileys(text)

    report_lines = [
        "CONTROL WORK 1. TASK 2B. VARIANT 15",
        "=" * 60,
        "Source text:",
        text,
        "=" * 60,
        "Variant task results:",
        f"Phone numbers with length 9 and starting with 29: {phone_numbers}",
        f"Words where the second letter is consonant and the third is vowel: {special_words}",
        f"Number of words ending with consonant: {consonant_end_count}",
        f"Rounded average word length: {average_word_length_rounded}",
        (
            f"Words with rounded average length: {words_with_average_length}"
            if words_with_average_length
            else f"There are no words with length {average_word_length_rounded}."
        ),
        f"Each seventh word: {each_seventh_word}",
        "=" * 60,
        "Common task results:",
        f"Total sentences: {sentence_count}",
        f"Declarative sentences: {sentence_types['Declarative']}",
        f"Interrogative sentences: {sentence_types['Interrogative']}",
        f"Imperative sentences: {sentence_types['Imperative']}",
        f"Average sentence length in characters: {average_sentence_length:.2f}",
        f"Average word length: {average_word_length:.2f}",
        f"Smileys count: {smiley_count}",
    ]

    if archive_info:
        report_lines.extend(
            [
                "=" * 60,
                "Archive information:",
                *archive_info,
            ]
        )

    return "\n".join(report_lines)


def run_task() -> None:
    """
    Runs Task 2B business logic.
    """
    try:
        text = read_text_from_file(INPUT_FILE)

        report = build_report(text)
        write_text_to_file(RESULT_FILE, report)

        archive_info = create_zip_archive(RESULT_FILE, ARCHIVE_FILE)

        final_report = build_report(text, archive_info)
        write_text_to_file(RESULT_FILE, final_report)

        print(final_report)
        print("=" * 60)
        print(f"Result was saved to '{RESULT_FILE}'.")
        print(f"Archive was created: '{ARCHIVE_FILE}'.")

    except FileNotFoundError as error:
        print(f"File error: {error}")
    except PermissionError as error:
        print(f"Permission error: {error}")
    except OSError as error:
        print(f"OS error: {error}")


def main() -> None:
    """
    Main program entry point.
    """
    while True:
        run_task()

        answer = input("Repeat program? (y/n): ").strip().lower()

        if answer == "n":
            print("Program finished.")
            break

        if answer != "y":
            print("Incorrect input. Program finished.")
            break


if __name__ == "__main__":
    main()