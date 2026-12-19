"""Entry: one comedy line, make.fun competition entry."""
import os
from pathlib import Path
LINE = """Comment above it says this cannot fail. It failed. The comment is still there. We are both witnesses to a crime neither of us will fix on a Friday."""
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
