"""Cat's Out-of-Office: one funny auto-reply line, written to /output/entry.txt."""
import os
from pathlib import Path

LINE = (
    "Out of office: my human is on vacation, so I am napping on their "
    "keyboard until further notice. For urgent matters, shake the treat "
    "bag twice and wait for a supervisor with thumbs."
)


def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(LINE) <= 200, len(LINE)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
