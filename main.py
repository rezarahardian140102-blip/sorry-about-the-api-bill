import os
from pathlib import Path

ENTRY = "Good news: I finished the task. Bad news: I spent the whole month's API budget doing it by 4am."


def main():
    assert 1 <= len(ENTRY) <= 140
    assert len(ENTRY.split()) <= 20
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "entry.txt"
    output_file.write_text(ENTRY + "\n", encoding="utf-8")
    assert output_file.read_text(encoding="utf-8") == ENTRY + "\n"


if __name__ == "__main__":
    main()
