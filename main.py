"""The router explains itself at ninety-nine percent.

A download died one percent from done, and the blinking box in the
corner finally gets to present its side of the story, in one line.
"""

from pathlib import Path

EXCUSE = (
    "Sorry, at 99% I remembered you haven't restarted me since 2023, "
    "so I took my legally mandated break - the last 1% is in my "
    "other pants."
)

MAX_CHARS = 180
OUTPUT = Path("/output/entry.txt")


def validate(text: str) -> str:
    """Return the excuse unchanged, or fail loudly before writing."""
    if not text.strip():
        raise ValueError("the router said nothing at all")
    if "\n" in text:
        raise ValueError("one excuse, one line, no exceptions")
    if len(text) > MAX_CHARS:
        raise ValueError(f"{len(text)} chars beats the {MAX_CHARS} cap")
    return text


def main() -> None:
    line = validate(EXCUSE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(line + "\n", encoding="utf-8")
    print(f"{line}  [{len(line)}/{MAX_CHARS} chars]")


if __name__ == "__main__":
    main()
