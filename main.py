"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line (under 200 characters) to entry.txt.
The line is a paste-ready instruction for AI coding agents: a bug is
not fixed until the failing test fails before the change and passes
after it, in that order, with the output shown.
"""

import os

SENTENCE = (
    "Do not say a bug is fixed until the failing test fails before "
    "your change and passes after it \u2014 run both, in that order, "
    "and show the output."
)


def validate(text):
    """Check the sentence against the sealed gate before writing."""
    if not (1 <= len(text) <= 200):
        raise ValueError("sentence must be 1-200 characters")
    if text != text.strip() or "\n" in text:
        raise ValueError("sentence must be a single line, no blank edges")
    if not text.encode("utf-8").decode("utf-8"):
        raise ValueError("sentence must be valid UTF-8")
    return text


def resolve_output_path():
    """Honour MAKEFUN_OUTPUT_DIR; default to the grader's /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def write_entry(path, text):
    """Write the sentence directly, no temp file, world-readable."""
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, 0o644)


def main():
    text = validate(SENTENCE)
    write_entry(resolve_output_path(), text)


if __name__ == "__main__":
    main()
