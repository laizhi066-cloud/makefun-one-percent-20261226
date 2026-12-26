# Last words at one percent: the famous "k", explained at last.
# Entry writer for the one-percent contest; cap is 159 chars.
import os
from pathlib import Path

LAST_LINE = "If I go dark mid-text, know this: \"k\" was never the message, I simply ran out of courage and battery."
CHAR_CAP = 159
DEST = Path("/output/entry.txt")


def check(text: str) -> str:
    if text != text.strip():
        raise SystemExit("last line carries stray padding")
    if len(text.splitlines()) != 1:
        raise SystemExit("last line must stay a single line")
    if not 1 <= len(text) <= CHAR_CAP:
        raise SystemExit(f"last line is {len(text)} chars, cap {CHAR_CAP}")
    return text


def main() -> None:
    line = check(LAST_LINE)
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(line + os.linesep, encoding="utf-8")
    print(f"one-percent entry: {len(line)} chars -> {DEST}")


if __name__ == "__main__":
    main()
