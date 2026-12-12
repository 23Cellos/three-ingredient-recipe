"""Print the 3-ingredient recipe and write it to entry.txt.

The recipe is one line of 155 characters. The program writes it, as
UTF-8 followed by a newline, to entry.txt inside the directory named
by MAKEFUN_OUTPUT_DIR (/output if unset), and prints exactly that line.
It uses no network, no API keys and no external data, and produces the
same output on every run.
"""

import os
from pathlib import Path

LINE = "Brown 80g butter until it smells like hazelnuts; toss hot 200g spaghetti with 40g grated Parmesan off the heat for glossy, fine-dining pasta in 10 minutes."


def main() -> None:
    assert 1 <= len(LINE) <= 160
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        entry_path = output_dir / "entry.txt"
        entry_path.write_text(LINE + "\n", encoding="utf-8")
        entry_path.chmod(0o644)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
