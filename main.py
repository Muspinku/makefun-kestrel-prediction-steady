"""Kestrel Prediction Steady sandbox entrypoint.

The live bot runs on our daemon (python/main.py). This sandbox program
only proves the bind: it copies PREDICTED.json from the repository
root to the output directory make.fun reads.
"""
import os
import shutil
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    src = here / "PREDICTED.json"
    if not src.exists():
        src = Path("/bot/PREDICTED.json")
    try:
        shutil.copyfile(src, out_dir / "PREDICTED.json")
    except OSError as exc:
        print(f"PREDICTED.json copy failed: {exc}", file=sys.stderr)
        return 1
    print("PREDICTED.json copied for bind verification")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
