"""Print the one-line excuse and optionally save it for make.fun."""

import os
from pathlib import Path

ENTRY = "I left on time, but my calendar invited me to a meeting in the elevator — and the elevator accepted."


def main() -> None:
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        directory = Path(output_dir)
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "entry.txt").write_text(f"{ENTRY}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
