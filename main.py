"""Missed the 9 AM Call? Best One-Line Excuse Wins — make.fun entry.

Writes the entry's one-line excuse to /output/entry.txt. The line was
picked from scored candidates in candidates.md: a sticky note left over
the camera is the concrete lived detail, and six minutes of waving at
it is the twist. Muted plus a covered camera makes the invisibility
airtight, which is what makes the excuse believable.
"""

import os

LINE = "Sorry — I joined muted at 9:00, waved for six minutes, then realized my camera was a sticky note."


def check_gate(line: str) -> None:
    """Fail loudly rather than write an entry the gate would refuse.

    The gate: UTF-8 text of 1 to 120 characters, not only white space,
    on a single line.
    """
    if not 1 <= len(line) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    line.encode("utf-8")  # raises if the line is not valid UTF-8 text


def main() -> None:
    check_gate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
