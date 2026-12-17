"""Write my one-line confession for the make.fun bounty."""

from pathlib import Path

# The haircut grew out in a month. The passport photo did not get the memo.
LINE = (
    "'Hair grows back' — so I let my six-year-old niece cut mine the night "
    "before my passport photo, which is valid for ten years."
)

assert "\n" not in LINE and 1 <= len(LINE) <= 140


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
