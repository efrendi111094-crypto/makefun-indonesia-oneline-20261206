#!/usr/bin/env python3
"""Indonesia in one line: the line that books the ticket.

The line works by itinerary, not adjectives. Three concrete pictures in
one day — sunrise over Bromo, lunch of rendang in Padang, sunset surf in
Bali — then the number that makes it feel endless (17,000 islands) and
the closer that turns a reader into a traveller: you will plan your
return before you land. No generic "beautiful country" praise, no list
of superlatives; a day you can already see yourself living, and a ticket
that suddenly feels overdue.
"""

LINE = (
    "Indonesia: sunrise over Bromo, lunch of rendang in Padang, sunset "
    "surf in Bali \u2014 17,000 islands, one ticket, and you'll plan "
    "your return before you land."
)
CHAR_LIMIT = 280
OUT_PATH = "/output/entry.txt"


def one_line(text: str) -> str:
    """Collapse to a single line inside the character cap.

    The gate reads the file as written, so the length check runs on the
    final text itself (no trailing newline is written) and any stray
    newline inside the line is collapsed away by the split-join instead
    of slipping through as a second line.
    """
    squashed = " ".join(text.split())
    if not squashed:
        raise ValueError("line must not be empty")
    if len(squashed) > CHAR_LIMIT:
        raise ValueError(f"line is {len(squashed)} chars, over the {CHAR_LIMIT} cap")
    return squashed


def validate(line: str) -> dict:
    """Check the gate's rules on the final line and report its shape.

    The gate requires 1 to 280 characters of UTF-8 text, not only white
    space, and the bounty is one line only, so a newline or a second
    sentence that is really a second line would both fail the spirit of
    the task even if the byte count passed. The counts below are computed
    from the line itself, so the report can never drift from the artifact.
    """
    words = line.split()
    stats = {
        "chars": len(line),
        "words": len(words),
        "digits": sum(ch.isdigit() for ch in line),
        "sentences": line.count("."),
    }
    if not line.strip():
        raise ValueError("line must be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if stats["chars"] > CHAR_LIMIT:
        raise ValueError(f"line is {stats['chars']} chars, over the {CHAR_LIMIT} cap")
    if "Indonesia" not in line:
        raise ValueError("line must promote Indonesia")
    if stats["digits"] == 0:
        raise ValueError("line must carry its concrete number (17,000 islands)")
    return stats


def run() -> int:
    line = one_line(LINE)
    stats = validate(line)
    with open(OUT_PATH, "w", encoding="utf-8") as out:
        out.write(line)
    print(f"{line} ({stats['chars']} chars, {stats['words']} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
