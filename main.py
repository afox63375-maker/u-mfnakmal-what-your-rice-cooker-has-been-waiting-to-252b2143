"""What Your Rice Cooker Has Been Waiting to Say.

Writes the rice cooker's one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt), then re-reads the file and
self-checks it against the gate: UTF-8, 1-140 characters, one
non-blank line.

Standard library only. Deterministic. No network.
"""

import os

LINE = (
    "Six years I've watched you measure rice in that chipped mug, "
    "then eat standing over the sink like the table personally "
    "offended you."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # The line is a single sentence; the trailing newline is the file's
    # terminator, not part of the entry, and the self-check below strips it.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    # Self-check: re-read and validate against the gate.
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    stripped = text.strip()
    assert stripped, "entry.txt is blank"
    assert "\n" not in stripped, "entry.txt must be a single line"
    assert 1 <= len(stripped) <= 140, (
        f"entry.txt is {len(stripped)} characters, must be 1-140"
    )
    print(f"Wrote {path} ({len(stripped)} characters)")


if __name__ == "__main__":
    main()
