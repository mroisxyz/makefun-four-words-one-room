from pathlib import Path
import os

ENTRY = 'Right before the anesthesia, the surgeon asked if I had questions: "Yeah, how many of these have you done?"'

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_path = out_dir / "entry.txt"
out_path.write_text(ENTRY.strip(), encoding="utf-8")
