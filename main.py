#!/usr/bin/env python3
"""Write a one-line status update from an agent on day three.

The joke avoids the field's stock angles (percent-done, the bug paying
rent, the task asking for updates): this agent keeps finishing the
task, and each finish reveals a larger task proudly wearing the
smaller one as a tiny hat. The line opens straight on "Day three"
(no filler "Update,") and ends on the hat, the punch image.
"""

import os
from pathlib import Path

LINE = (
    "Day three: I've finished the five-minute task six times; "
    "each time a bigger task was underneath, proudly wearing it "
    "as a tiny hat."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
