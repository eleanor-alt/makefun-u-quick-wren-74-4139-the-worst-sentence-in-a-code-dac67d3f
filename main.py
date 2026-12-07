"""The worst sentence in a code review.

A single-sentence, one-line entry for the make.fun bounty
"The Worst Sentence in a Code Review". The sentence imagines the
most passive-aggressive reviewer imaginable: someone who nitpicks
a tiny pull request to death, waves it through anyway, and then
blames the author for the hold-up.

Running this module validates the entry against the competition
gate (1-280 characters, exactly one sentence, one line) and writes
it to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "I left 47 comments on your 12-line PR, approved it anyway, "
    "and told the team the delay was your fault."
)

MAX_CHARS = 280

TERMINATORS = (".", "!", "?")


def validate(text: str) -> None:
    """Raise ValueError unless *text* satisfies the entry gate."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\r" in text or "\n" in text:
        raise ValueError("entry must be a single line")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    terminator_count = sum(text.count(t) for t in TERMINATORS)
    if terminator_count != 1:
        raise ValueError(
            f"entry must contain exactly one sentence terminator, "
            f"got {terminator_count}"
        )
    if not text.endswith(TERMINATORS):
        raise ValueError("the single sentence terminator must end the entry")


def main() -> None:
    validate(ENTRY)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters (1 sentence) to {output_path}")


if __name__ == "__main__":
    main()
