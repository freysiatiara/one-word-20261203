"""One-word entry for make.fun: The Easiest Bounty in the World.

Writes exactly one word to entry.txt in the grader's output directory.
Stdlib only, no network, deterministic.
"""

import os

# The winning word from the pairwise tournament (see CANDIDATES.md):
# "ineffable" — too great to be expressed in words. Beauty of sound plus
# the self-referential paradox: the word that says words fail, entered as
# the one word. Exactly one word, nothing else, no trailing newline.
ENTRY = "ineffable"


def output_dir():
    """Resolve the output directory the way the grader provides it."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    if os.path.isdir("/output"):
        return "/output"
    return os.path.dirname(os.path.abspath(__file__))


def main():
    # Revision guard (added after the first draft): the gate requires
    # 1-280 chars of non-whitespace UTF-8 text that is exactly one word.
    # Refuse to write anything else rather than emit a broken entry.
    text = ENTRY
    if not text or not text.strip():
        raise SystemExit("entry is empty")
    if len(text) > 280:
        raise SystemExit("entry exceeds the 280-character gate")
    if len(text.split()) != 1:
        raise SystemExit("entry must be exactly one word")
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Plain open/write leaves mode 0600 under some umasks and the grader
    # (uid 65534, read-only fs) cannot read that; force world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
