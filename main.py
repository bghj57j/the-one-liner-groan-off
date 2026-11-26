import os
from pathlib import Path

# A fresh dinner-table groaner, written as one line.
JOKE = "I told the peas to stop fighting at dinner. They said, 'We're just trying to squash the beef.'"

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
with (output_dir / "entry.txt").open("w", encoding="utf-8", newline="") as entry:
    entry.write(JOKE)
