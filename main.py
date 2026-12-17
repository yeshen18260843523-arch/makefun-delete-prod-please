"""A small note left on the doorstep of a very large accident."""

from pathlib import Path

NOTE_ON_THE_FRIDGE = (
    "I'm terribly sorry: I deleted the production database by mistake, "
    "and that's entirely on me — please let me make tea and stay to help "
    "rebuild every table with you."
)
DESTINATION = Path("/output/entry.txt")


def check_the_note_is_fit_to_leave(note: str) -> str:
    lowered = note.lower()
    if "sorry" not in lowered:
        raise ValueError("A note like this begins with an apology, not an explanation.")
    if "please" not in lowered:
        raise ValueError("Catastrophe is no excuse for forgetting one's manners.")
    if "entirely on me" not in lowered:
        raise ValueError("Own the mistake plainly; nobody else is to be handed the blame.")
    if "\n" in note:
        raise ValueError("One line only — a longer note starts to sound like a press release.")
    if not 1 <= len(note) <= 200:
        raise ValueError(f"The note is {len(note)} characters; courtesy must fit in 200.")
    if "help" not in lowered or "rebuild" not in lowered:
        raise ValueError("An apology without an offer to help rebuild is only half a note.")
    if note != note.strip():
        raise ValueError("Trim the note's edges; a tidy apology starts with tidy margins.")
    return note


def leave_the_note() -> None:
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(check_the_note_is_fit_to_leave(NOTE_ON_THE_FRIDGE), encoding="utf-8")


if __name__ == "__main__":
    leave_the_note()
