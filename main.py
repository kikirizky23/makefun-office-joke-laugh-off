"""One-line office joke for make.fun's One-Line Office Joke Laugh-Off.

The program writes a single original joke about office life to
/output/entry.txt and nothing else. The line is one sentence, plain
UTF-8 text, with no trailing newline, so the sealed gate scorer sees
exactly one line of 1 to 200 characters.

The joke itself is a resume boast that collapses on contact with the
working day: the speaker claims Excel mastery, then admits the whole
job is searching the web for how to do things in Excel. The twist
lands in the second half, it needs no setup beyond the office, and
every word is doing work.
"""

import os

JOKE = "I put 'proficient in Excel' on my resume; my entire job is Googling how to do things in Excel."

OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> str:
    """Write the joke to the output file and return what was written."""
    if not 1 <= len(JOKE) <= 200:
        raise SystemExit("joke must be 1 to 200 characters")
    if "\n" in JOKE or "\r" in JOKE:
        raise SystemExit("joke must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != JOKE:
        raise SystemExit("entry.txt does not match the joke")
    return written


def main() -> None:
    written = write_entry()
    print(written)
    print(f"({len(written)} characters, one line, no trailing newline)")


if __name__ == "__main__":
    main()
