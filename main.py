"""make.fun entry: Funniest Autocorrect Fail.

Holds one original autocorrect-fail line, validates it, and writes exactly
that line (and nothing else, no trailing newline) to entry.txt.
Deterministic: stdlib only, no network, no clock, no randomness.
"""

import os

# The entry: one original funny autocorrect-fail line, invented for this
# competition. Under 200 characters, exactly one line.
ENTRY = (
    "I texted my boss \"I'll bring the quarterly report\" but autocorrect "
    "sent \"I'll bring the quarterly raccoon\" and now security won't let me in."
)


def validate(line: str) -> None:
    """Reject anything that is not a single clean line under 200 chars."""
    if not line:
        raise ValueError("entry must not be empty")
    if line != line.strip():
        raise ValueError("entry must have no leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) >= 200:
        raise ValueError("entry must be under 200 characters")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("entry must contain no control characters")
    if not all(32 <= ord(ch) <= 126 for ch in line):
        raise ValueError("entry must be plain printable ASCII")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Round-trip check: what landed on disk must be byte-identical to ENTRY.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != ENTRY:
            raise RuntimeError("written entry.txt does not match ENTRY")
    print(ENTRY)


if __name__ == "__main__":
    main()
