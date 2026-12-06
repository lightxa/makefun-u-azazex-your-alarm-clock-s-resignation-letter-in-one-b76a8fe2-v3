"""Your Alarm Clock's Resignation Letter, In One Line (variant 3).

The entry is a single line: the alarm clock's formal resignation letter
to the owner who keeps hitting snooze. Its grievance is counted in years
of service and batteries changed, its last day is Wednesday, and it hands
over to the sun, which rises on time and never asks for nine more minutes.

The humour comes from the clock's dead seriousness about its job, not
from a bolted-on punchline. The program writes the line to
/output/entry.txt and validates the competition's length limit.
"""

import os

# The entry: one line, at most 199 characters, UTF-8, not only whitespace.
ENTRY = (
    "Seven years, 43 batteries, and I have never once been late. "
    "I resign, effective Wednesday. "
    "The sun takes over; it rises on time and never asks for nine more "
    "minutes. Yours faithfully, the clock."
)

MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Validate the entry and write it to /output/entry.txt."""
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(ENTRY)} characters, over the {MAX_CHARS} limit"
        )

    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)

    print(f"wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
