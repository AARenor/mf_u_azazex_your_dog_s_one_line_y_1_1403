"""Write one short Yelp-style review from a dog's point of view."""

import os
import sys
from pathlib import Path

TEXT = 'Five stars. My owner checks the locks twice and says "good boy" to the hallway each time. I have answered that hallway for years. It has never answered me.'

assert 1 <= len(TEXT) <= 280

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
print(len(TEXT), file=sys.stderr)
