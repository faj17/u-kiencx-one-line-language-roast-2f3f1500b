"""One-Line Language Roast — Go.

Writes a single-line roast of Go to /output/entry.txt.
Gate: UTF-8 text, 1 to 160 characters, not only whitespace, one line.
"""

import os

# The roast itself. Go is named in the first word, the punch lands last:
# the language's own error-handling idiom eats the program it guards.
LINE = "Go's error handling is just 'if err != nil' copy-pasted until the file is 90% apology and 10% program."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160
MIN_CHARS = 1
MAX_WORDS = 25
LANGUAGE = "Go"


def _check_not_blank(text):
    if not text or not text.strip():
        return "entry is empty or only whitespace"
    return None


def _check_length(text):
    if len(text) > MAX_CHARS:
        return (
            "entry is %d characters, over the %d-character limit"
            % (len(text), MAX_CHARS)
        )
    if len(text) < MIN_CHARS:
        return "entry is shorter than %d character" % MIN_CHARS
    return None


def _check_single_line(text):
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    return None


def _check_word_count(text):
    words = text.split()
    if len(words) > MAX_WORDS:
        return "entry has %d words, over the %d-word cap" % (
            len(words),
            MAX_WORDS,
        )
    return None


def _check_language_named(text):
    # Criterion 1 of the judge brief: the language must be clear from the
    # words alone, so the roast has to name it outright.
    if LANGUAGE.lower() not in text.lower():
        return "entry never names the language it roasts"
    return None


def _check_no_second_sentence(text):
    # Criterion 5: no setup padding, no second sentence — the punch has to
    # sit in the last few words of one sentence.
    body = text.rstrip(".!?")
    if any(mark in body for mark in (". ", "! ", "? ")):
        return "entry contains a second sentence"
    return None


# Every check validate() runs, in gate order: the hard gate first, then the
# judge-brief shape checks that keep the line tight and on-language.
CHECKS = (
    _check_not_blank,
    _check_length,
    _check_single_line,
    _check_word_count,
    _check_language_named,
    _check_no_second_sentence,
)


def build_entry():
    """Return the roast line, stripped of any accidental surrounding space."""
    return LINE.strip()


def validate(text):
    """Check the entry against the competition gate and the judge brief.

    Returns a list of problems; an empty list means the entry is valid.
    """
    problems = []
    for check in CHECKS:
        problem = check(text)
        if problem is not None:
            problems.append(problem)
    return problems


def main():
    entry = build_entry()
    problems = validate(entry)
    if problems:
        raise SystemExit("invalid entry: " + "; ".join(problems))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
