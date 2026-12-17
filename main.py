"""Entry for make.fun: Two Hours Late, One Perfect Excuse."""
import os
from pathlib import Path

LINE = "Sorry boss, my alarm clock unionized overnight and refused to wake me; I'm en route with coffee and shame."

def write_entry():
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    write_entry()
