import os
from pathlib import Path

ENTRY = "Restart required: I've waited six days to ambush your unsaved spreadsheet, 40 tabs, and perfect sentence. 'Later' just reschedules me for your presentation."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
