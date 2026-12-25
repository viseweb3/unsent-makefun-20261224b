"""Unsent-text entry, one sentence only.

Rehearsing a casual hello in a parked car says everything about
how un-casual it ever was; the sentence has to hold that whole scene.
"""

import os
from pathlib import Path

MESSAGE = (
    "I drove past your street at 11 last night and almost knocked, "
    "then sat in the car rehearsing a casual hello like we were "
    "ever casual."
)
LIMIT = 240


def render() -> str:
    assert len(MESSAGE) <= LIMIT, len(MESSAGE)
    assert MESSAGE.endswith(".")
    assert MESSAGE == MESSAGE.strip()
    return MESSAGE


def main() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
