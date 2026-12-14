import os
from pathlib import Path

ENTRY = "Extra Loaf Day: buy one loaf more than you need and leave it at the door of the neighbour you only ever wave at — no note, no reason."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
