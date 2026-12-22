#!/usr/bin/env python3
"""Write one sentence naming the best instant-noodle upgrade.

The upgrade is a single egg yolk, emulsified off the heat with the
seasoning and starchy noodle water so it coats the noodles instead of
scrambling or thinning into the broth.
"""

import os
from pathlib import Path

SENTENCE = (
    "Off the heat, whisk one egg yolk with the seasoning and 3 spoonfuls "
    "of starchy noodle water, then toss 30 seconds until a glossy, silky, "
    "savory sauce clings to every strand."
)


def main() -> None:
    # Guard the competition constraints: one sentence, at most 180 chars.
    assert len(SENTENCE) <= 180
    assert SENTENCE.endswith(".") and SENTENCE.count(".") == 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(SENTENCE + "\n", encoding="utf-8")
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
