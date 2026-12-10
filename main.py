#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes a single sentence -- a letter to the writer's own future self
about one crypto lesson worth remembering -- to
<output dir>/entry.txt. The output directory comes from the
MAKEFUN_OUTPUT_DIR environment variable and defaults to /output.

Python 3.13 standard library only, no network access.
"""

import os
import sys

LINE = (
    "Dear future me, remember the night you sold half your ETH at 2am "
    "because a stranger's chart scared you, and never again let someone "
    "else's fear decide what your own conviction is worth."
)

MAX_CHARS = 500
# The gate: /output/entry.txt must be UTF-8 text of 1 to 500
# characters, not only white space.
PROFANITY = (
    "damn",
    "hell",
    "shit",
    "fuck",
    "bitch",
    "bastard",
    "asshole",
)


def _is_english(line: str) -> bool:
    """True when the line is plain ASCII English (no non-ASCII text)."""
    return all(ord(ch) < 128 for ch in line)


def _is_family_friendly(line: str) -> bool:
    """True when the line contains no word from the profanity list."""
    lowered = line.lower()
    return not any(word in lowered for word in PROFANITY)


def _check_format(line: str) -> None:
    """Format gates: non-blank, single line, 1-500 characters, ASCII."""
    if not line or not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if not _is_english(line):
        raise ValueError("entry must be in English (ASCII text)")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")


def _check_single_sentence(line: str) -> None:
    """Single-sentence gate: exactly one period, the terminal one."""
    if not line.endswith(".") or line.endswith(".."):
        raise ValueError("entry must end with a single terminal period")
    if line.count(".") != 1:
        raise ValueError("entry must contain exactly one period")
    body = line[:-1]  # strip the terminal period
    if ". " in body or "!" in line or "?" in line:
        raise ValueError("entry must be a single sentence")


def _check_letter_gates(line: str) -> None:
    """Letter gates: addressed to the writer's own future self, naming the
    crypto lesson (ETH), family friendly, and carrying the lesson as a
    resolution the future self must keep ("never again")."""
    if not _is_family_friendly(line):
        raise ValueError("entry must be family friendly")
    if not line.startswith("Dear future me"):
        raise ValueError(
            "entry must be a letter addressed to the writer's future self"
        )
    if "ETH" not in line:
        raise ValueError("entry must name the crypto lesson (ETH)")
    if "never again" not in line.lower():
        raise ValueError(
            "entry must carry the lesson as a resolution (never again)"
        )


def validate(line: str) -> None:
    """Check the entry line against the competition rules.

    Format gates: non-blank, single line, 1-500 characters (the gate),
    exactly one sentence -- one terminal period, no sentence break
    (". ") inside, no other sentence terminator (! or ?), ASCII English,
    family friendly. Letter gates: the line must address the writer's
    own future self ("Dear future me") and name a crypto lesson (ETH),
    so a generic essay or a piece of advice aimed at nobody cannot pass,
    and must carry the lesson as a resolution ("never again").
    """
    _check_format(line)
    _check_single_sentence(line)
    _check_letter_gates(line)


def main() -> int:
    try:
        validate(LINE)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Write atomically (temp file in the same directory, then rename) so a
    # crash can never leave a half-written entry behind, then read the file
    # back and re-validate what actually landed on disk.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.replace(tmp_path, path)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        print("error: entry.txt on disk does not match the validated line",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
