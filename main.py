"""One sentence that makes a stranger smile — make.fun entry.

Writes one sentence to /output/entry.txt: a warm, slightly clever line
for a complete stranger. Stdlib only, deterministic, no network, no clock.
"""

import os

ENTRY = (
    "You look like the kind of person who holds the elevator for strangers, "
    "so consider this your elevator: I hope today holds the door open for you too."
)

MAX_CHARS = 280


def validate_entry(entry: str) -> None:
    """Guard the competition gate: 1-280 chars, one sentence, not only white space."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def write_entry(entry: str, out_dir: str = "/output") -> str:
    """Write the entry exactly, no trailing newline; return the path."""
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    return target


def main() -> None:
    validate_entry(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
