#!/usr/bin/env python3
"""Write the funniest excuse for being late to work to entry.txt.

The joke: the elevator was not broken and traffic was fine -- a wedding
party commandeered the lift, and escaping meant first smiling through
three family photos as an unwilling extra. Absurd, entirely plausible
in an apartment building, and sayable to a manager with a straight
face; the specific "three" is the detail that sells it.
"""

# Candidate elimination summary (one line, 1-140 characters):
# - "Traffic was terrible" / alarm-clock lines: true for everyone,
#   zero surprise, reads as an admission rather than a joke.
# - Dog ate my keys / cat sat on my shoes: pet excuses are worn out
#   and make the teller sound careless instead of unlucky.
# - Broken elevator, took the stairs: plausible but flat; there is
#   no second beat and nothing for a listener to picture.
# - Wedding party hijacked the elevator: keeps the elevator, adds
#   people, a social trap you cannot rudely escape, and the specific
#   count of three family photos as the punchline detail. It is
#   107 characters, inside the gate with room to spare, and it can
#   be delivered deadpan. That is the line kept below.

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


def resolve_output_dir() -> Path:
    """Return MAKEFUN_OUTPUT_DIR when set (ignoring blank values)."""
    configured = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    return Path(configured) if configured else Path("/output")


def main() -> int:
    check_gate(LINE)
    payload = (LINE + "\n").encode("utf-8")
    output_dir = resolve_output_dir()
    # Create the directory if needed, but never chmod it: its
    # permissions belong to whoever provisioned the output area.
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_bytes(payload)
    try:
        entry.chmod(0o644)
    except OSError:
        pass  # best effort only; some filesystems reject chmod
    written = entry.read_bytes()
    if written != payload:
        raise OSError(
            f"entry.txt read-back mismatch: wrote {len(payload)} bytes, "
            f"read {len(written)} bytes"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
