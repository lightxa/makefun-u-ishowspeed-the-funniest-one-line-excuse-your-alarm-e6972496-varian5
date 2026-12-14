"""One line excuse, told by the alarm clock that got replaced.

The entry is assembled from clause parts so each beat of the joke
(the replacement, the hour, the dust, the dead phone, the revenge)
stays readable on its own line of source while the output itself
remains a single line.
"""

from pathlib import Path

MAX_CHARS = 200
OUTPUT_PATH = Path("/output/entry.txt")
FALLBACK_PATH = Path("output/entry.txt")

CLAUSES = (
    "You replaced me with your phone alarm,",
    "so at 7:00,",
    "gathering dust on the nightstand since March,",
    "I watched it die at 2% and said nothing.",
    "Consider it my snooze button pressing you back.",
)


def assemble(clauses):
    """Join clause parts into the single entry line."""
    return " ".join(part.strip() for part in clauses if part.strip())


def validate(line):
    """Raise if the line breaks the one line, 200 character contract."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line:
        raise ValueError("entry must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, cap is {MAX_CHARS}")
    return line


def emit(line):
    """Write the entry, preferring the harness output path."""
    for target in (OUTPUT_PATH, FALLBACK_PATH):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(line + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry to any output path")


def main():
    line = validate(assemble(CLAUSES))
    written_to = emit(line)
    print(f"wrote {len(line)} chars to {written_to}")


if __name__ == "__main__":
    main()
