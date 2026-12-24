"""Write the entry text (133 of 240 characters allowed)."""

import os
from pathlib import Path

ENTRY = 'I drove past your street at 11 last night and almost knocked, then sat in the car rehearsing a casual hello like we were ever casual.'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
