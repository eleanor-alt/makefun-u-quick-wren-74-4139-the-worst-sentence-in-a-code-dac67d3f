"""The Worst Sentence in a Code Review — make.fun entry.

Writes a single painful, specific one-line code review comment
to /output/entry.txt.

Python 3.13, standard library only. Deterministic: the same
sentence is written on every run.
"""

from pathlib import Path

# The entry: one sentence, specific about real code review work —
# a comment count, a tiny diff, an approval given anyway, and the
# blame quietly passed on to the author.
ENTRY = (
    "I left 47 comments on your 12-line PR, approved it anyway, "
    "and told the team the delay was your fault."
)

MAX_CHARS = 280
TERMINATORS = (".", "!", "?")


def validate(text: str) -> None:
    """Enforce the gate: 1-280 chars, one sentence, no hidden newlines."""
    if not text.strip():
        raise SystemExit("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if any(ch in text for ch in "\r\n"):
        raise SystemExit("entry must be a single line")
    terminators = sum(text.count(t) for t in TERMINATORS)
    if terminators != 1 or not text.endswith(TERMINATORS):
        raise SystemExit("entry must be exactly one sentence")


def main() -> None:
    text = ENTRY.strip()
    validate(text)

    out_path = Path("/output") / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text + "\n", encoding="utf-8")

    print(f"wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
