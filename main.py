"""Write one short late-excuse line for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "Late Again writes the excuse so you don't have to. Tell it 'bus' and it sends your manager a calm note with a map pin, a time, and the number of the bus that never came. Your coffee is still hot when the reply lands."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    elif "OUTPUT_DIR" in os.environ:
        output_dir = os.environ["OUTPUT_DIR"]
    else:
        output_dir = "/output"
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
