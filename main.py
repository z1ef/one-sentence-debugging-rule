#!/usr/bin/env python3
"""The One-Sentence Debugging Rule - make.fun bounty entry.

Writes a single debugging rule (at most 200 characters) to
/output/entry.txt. Standard library only, no network access,
deterministic: every run writes the exact same bytes.

The rule names one real trap - a deploy that reports success while
changing nothing, i.e. a silent failure - and hands over one concrete
move: compare sha256 hashes of the running artifact and the built one
before reading any code.
"""

from pathlib import Path

ENTRY = (
    "A deploy that reports success but changes nothing is a silent "
    "failure, not a pass: sha256sum the running artifact against the "
    "built one before you read a single line of code."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
