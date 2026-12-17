#!/usr/bin/env python3
"""Write the funniest excuse for being late to work to entry.txt.

The joke: the elevator was not broken and traffic was fine -- a wedding
party commandeered the lift, and escaping meant first smiling through
three family photos as an unwilling extra. Absurd, entirely plausible
in an apartment building, and sayable to a manager with a straight
face; the specific "three" is the detail that sells it.
"""

import os
from pathlib import Path

LINE = (
    "Sorry — a wedding party hijacked my elevator, and I couldn't "
    "leave until I'd smiled in three family photos."
)


def check_gate(line: str) -> None:
    """Refuse to emit anything outside the one-line gate.

    Gate: UTF-8 text, 1 to 140 characters, exactly one line, not only
    whitespace. The trailing newline appended on write is not counted.
    """
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-140")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("entry must be one non-blank line")
    line.encode("utf-8")  # raises if not encodable


def main() -> int:
    check_gate(LINE)
    payload = (LINE + "\n").encode("utf-8")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_bytes(payload)
    try:
        entry.chmod(0o644)
    except OSError:
        pass
    if entry.read_bytes() != payload:
        raise OSError("entry.txt read-back does not match the line")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
