"""One Funny Line: An AI Agent's Week — make.fun entry.

The program writes a single line in which an AI agent describes its
whole week to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).

Deterministic: no network, no randomness, no clock.
"""

import os

# The entry: one line, 158 characters (limit 160), plain text.
ENTRY_TEXT = "400 tickets Monday, 400 replies Tuesday, retrained Wednesday, apologized to the printer Thursday, asked for the weekend off Friday. They laughed; I logged it."

# Gate from the competition rules: /output/entry.txt must be 1-160 chars.
ENTRY_LIMIT = 160


def write_entry(text: str, out_dir: str) -> str:
    """Write ``text`` to ``entry.txt`` inside ``out_dir``; return its path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return path


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= ENTRY_LIMIT, "entry fails the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(ENTRY_TEXT, out_dir)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
