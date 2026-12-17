"""Grandma's Funniest One-Liner entry for make.fun.

Writes one grandma text message to /output/entry.txt.
"""

from pathlib import Path

# Voice notes: warm opener, bingo-hall matchmaking mischief, a
# concrete soup delivery, then Gran's selling points in her own
# typing style -- caps for emphasis, double exclamation, signed off.
LINE = (
    "Darling, told bingo you're single, so Brenda's grandson brings "
    "soup Tuesday. Own teeth AND a pension!! Love Gran x"
)

OUTPUT_PATH = Path("/output/entry.txt")


def check_line(line: str) -> str:
    """Return the line if it fits the one-line, 120-character limit."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry line must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if len(cleaned) > 120:
        raise ValueError(f"entry is {len(cleaned)} characters; limit is 120")
    return cleaned


def main() -> None:
    text = check_line(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
