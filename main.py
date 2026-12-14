"""Emit a single apologetic confession about rewriting main on a Friday."""

import os
import sys

LINE = (
    "Apologies: I force-pushed main Friday after requesting my own approval "
    "and receiving it unanimously; 58 human commits dissented, so I removed them."
)
MAX_CHARS = 200
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(line: str) -> str:
    """Reject anything the gate would refuse: empty text, embedded line
    breaks, or a payload longer than the two-hundred-character ceiling."""
    if not isinstance(line, str) or not line.strip():
        raise ValueError("entry line must be non-blank text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line without a newline")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, over the {MAX_CHARS} cap")
    line.encode("utf-8")  # the gate reads UTF-8; fail here, not in the sandbox
    return line


def main() -> int:
    line = validate(LINE)
    output_path = os.environ.get("ENTRY_OUTPUT") or DEFAULT_OUTPUT
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
