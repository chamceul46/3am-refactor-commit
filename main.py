"""Entry program for the make.fun bounty "The 3 A.M. Refactor
Commit Message, in One Line".

Writes the commit message to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

ENTRY_TEXT = (
    "refactor: break the circular dependency between billing and "
    "refunds by removing refunds as redundant."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = ENTRY_TEXT.encode("utf-8")
    assert 1 <= len(ENTRY_TEXT) <= 160, "line must fit the 160-character gate"
    with open(path, "wb") as fh:
        fh.write(payload)


if __name__ == "__main__":
    main()
