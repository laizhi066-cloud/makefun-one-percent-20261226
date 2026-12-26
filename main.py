# A phone at 1 percent confesses what that last text really was.
import os

LINE = "If I go dark mid-text, know this: \"k\" was never the message, I simply ran out of courage and battery."
LIMIT = 159


def main() -> None:
    if LINE != LINE.strip():
        raise ValueError("entry must not carry leading or trailing space")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must stay on a single line")
    if not 1 <= len(LINE) <= LIMIT:
        raise ValueError(f"entry length {len(LINE)} outside 1..{LIMIT}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
