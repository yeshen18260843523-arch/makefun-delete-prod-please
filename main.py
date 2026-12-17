"""A one-line farewell note to a production database, gone too soon.

The whole entry is a single sentence: the pleading message someone
types into the incident channel seconds after dropping prod, when
blaming the confirmation dialog feels easier than owning the click.
"""

from pathlib import Path

# The entry itself: a breakup-note plea, addressed directly to prod.
FAREWELL_NOTE = (
    "Please, prod, don't leave like this — I know I dropped you, but in "
    "my defense, the confirmation box asked so politely I thought it "
    "was a compliment."
)

MAX_CHARS = 200


def scrutinize_farewell(note):
    """Check the note against the contest rules and its own joke."""
    problems = []

    if "\n" in note or "\r" in note:
        problems.append("note must be a single line")
    if len(note) > MAX_CHARS:
        problems.append(f"note is {len(note)} chars, limit is {MAX_CHARS}")
    if note != note.strip():
        problems.append("note has leading or trailing whitespace")
    if "  " in note:
        problems.append("note contains double whitespace")
    if not note.endswith("."):
        problems.append("note must end with a period")

    # Content guards: the joke only lands if the plea and the culprit
    # (that overly polite confirmation box) both stay in the sentence.
    if "please" not in note.lower():
        problems.append("note must actually say please")
    if "confirmation box" not in note:
        problems.append("note must blame the confirmation box")
    if not note.startswith("Please, prod,"):
        problems.append("note must open by pleading with prod directly")
    if "I dropped you" not in note:
        problems.append("note must admit to dropping prod")

    if problems:
        raise ValueError("; ".join(problems))
    return note


def deliver(note):
    """Write the note to /output/entry.txt, or beside this script."""
    preferred = Path("/output/entry.txt")
    try:
        preferred.parent.mkdir(parents=True, exist_ok=True)
        preferred.write_text(note, encoding="utf-8")
        return preferred
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(note, encoding="utf-8")
        return fallback


def main():
    note = scrutinize_farewell(FAREWELL_NOTE)
    destination = deliver(note)
    print(note)
    print(f"({len(note)} characters, written to {destination})")


if __name__ == "__main__":
    main()
