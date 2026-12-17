"""Two-hours-late excuse: under 25 words and 180 characters."""
import os
from pathlib import Path

ENTRY = (
    "Sorry boss, my alarm clock unionized overnight and refused "
    "to wake me; I'm en route with coffee and shame."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
