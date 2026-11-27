"""One Line to Your Younger Self.

Writes the single line I would send back to my younger self to the
file the make.fun program/v1 harness grades: ``<output-dir>/entry.txt``.

The output directory comes from the ``MAKEFUN_OUTPUT_DIR`` environment
variable, which the grader sets to its ``/output`` mount. When it is
not set (a local run), the program falls back to ``/output`` if that
directory exists, and to ``./out`` otherwise, so the documented local
run works unchanged::

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

The program is deterministic: every run writes exactly the same bytes.
"""

import os
import sys

# The line itself: one sentence, one breath, in English. It is written
# to the younger self of someone who builds machines that earn while
# he sleeps through the night and wakes after sunrise -- and who only
# learned late that the body doing the building is not replaceable.
LINE = (
    "Sleep before sunrise -- your machines earn while you rest, "
    "and the body you burn through now is the only one you'll ever get."
)

ENTRY_FILENAME = "entry.txt"
MAX_CHARS = 200


def validate_line(line: str) -> None:
    """Fail loudly if the line breaks the bounty gate.

    The gate requires 1 to 200 characters of UTF-8 text, not only
    whitespace, and the brief requires a single line with no second
    sentence doing the work -- so a newline or a second sentence
    terminator inside the line is a bug, not a style choice.
    """
    if not line or line.strip() == "":
        raise ValueError("entry line must not be empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if line.count(".") > 1 or "!" in line or "?" in line:
        raise ValueError("entry line must be one sentence, no extra terminators")


def read_back_entry(entry_path: str) -> str:
    """Read the written entry back and return its exact contents."""
    with open(entry_path, "r", encoding="utf-8", newline="") as handle:
        return handle.read()


def resolve_output_dir() -> str:
    """Return the directory the entry file goes into."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return override
    if os.path.isdir("/output"):
        return "/output"
    return "out"


def main() -> int:
    validate_line(LINE)
    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, ENTRY_FILENAME)
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    written = read_back_entry(entry_path)
    if written != LINE:
        raise ValueError(
            f"read-back mismatch: wrote {len(LINE)} chars, "
            f"read back {len(written)} chars"
        )
    validate_line(written)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
