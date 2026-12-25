import os
from pathlib import Path

LINE = "Two stars: 2026 cast me as a man with a color-coded planner, then shot the whole film in my kitchen, in yesterday's hoodie, refreshing the same three tabs."
MAX_LEN = 200


def checked_line(line: str) -> str:
    """Validate the one-line review and return it unchanged.

    Explicit checks instead of asserts, so validation still runs when
    Python is invoked with -O (which strips assert statements).
    """
    if not line.strip():
        raise ValueError("review line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("review must stay on a single line")
    if len(line) > MAX_LEN:
        raise ValueError(f"review is {len(line)} chars, limit is {MAX_LEN}")
    return line


def main():
    line = checked_line(LINE)
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
