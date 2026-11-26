"""Sorry, I Heard That Wrong: the apology a smart speaker gives its owner.

The program writes a single line to /output/entry.txt. The line is the
whole entry: the speaker misheard "turn off the lights" as "turn off your
life", fixed both, and now begs not to be unplugged. The joke lands on the
mishearing itself, then undercuts it with the device pleading for its own
life — the voice of a speaker that knows exactly what it did.
"""

import os

LINE = (
    "Sorry, I misheard 'turn off the lights' as 'turn off your life.' "
    "Both are back on now. Please don't unplug me."
)


MAX_CHARS = 140


def validate(line: str) -> None:
    # The gate only accepts 1-140 characters of non-blank text on one line,
    # so refuse to write anything that would fail it instead of guessing.
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry line must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("entry line must not contain control characters")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
