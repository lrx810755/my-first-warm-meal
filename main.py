# Entry line: 154 characters, within the 160-character limit.
import os
from pathlib import Path

LINE = (
    "I held it at setting 9 for four minutes because you haven't emptied "
    "my crumb tray since March 3; call it charcoal — I call it my first "
    "warm meal all year."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
