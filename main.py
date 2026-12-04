"""Office Joke-Off - The One-Sentence Office Joke-Off.

Writes one original office-life joke, a single sentence of 130 characters,
to entry.txt in the output directory (``/output`` by default, or
``$MAKEFUN_OUTPUT_DIR`` when set).

The joke:

    My manager called my desk plants "clutter," so I gave them to him,
    and now he waters them daily and calls it biophilic leadership.

The program is fully deterministic and relies solely on the Python
standard library: every run emits the same fixed text with no trailing
newline, so the output bytes never vary between runs.
"""

import os
import sys

JOKE = (
    'My manager called my desk plants "clutter," so I gave them to him, '
    "and now he waters them daily and calls it biophilic leadership."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
