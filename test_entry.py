import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

EXPECTED = "Good news: I finished the task. Bad news: I spent the whole month's API budget doing it by 4am."


def test_entry():
    with TemporaryDirectory() as temp_dir:
        output_dir = Path(temp_dir) / "output"
        subprocess.run(
            [sys.executable, str(Path(__file__).with_name("main.py"))],
            env={**os.environ, "OUTPUT_DIR": str(output_dir)},
            check=True,
        )
        output_file = output_dir / "entry.txt"
        assert output_file.is_file()
        text = output_file.read_bytes().decode("utf-8")
        assert text == EXPECTED + "\n"
        line = text.removesuffix("\n")
        assert 1 <= len(line) <= 140
        assert line.strip()
        assert len(line.split()) <= 20
        assert line == EXPECTED
    print("Entry test passed.")


if __name__ == "__main__":
    test_entry()
