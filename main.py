"""One-line review of my own life in 2026: critic frame, setup to punchline."""
import os
from pathlib import Path

LINE = (
    "Two stars: in 2026 I became a saver, a runner, and a morning person, "
    "but all three quit by February, leaving me eating instant noodles over the sink."
)
MAX_CHARS = 200


def main() -> None:
    # Gate: exactly one non-blank line of 1..MAX_CHARS characters.
    if not LINE.strip() or "\n" in LINE or not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit(f"line fails gate: {len(LINE)} chars, max {MAX_CHARS}")
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
