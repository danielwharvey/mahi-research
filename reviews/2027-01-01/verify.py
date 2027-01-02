"""Offline verification of the 2027-01-01 MAHI source checkpoint."""
from pathlib import Path
import hashlib
import re
import sys

here = Path(__file__).resolve().parent
root = here.parents[1]
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

pins = {}
for line in (here / "sources.sha256").read_text().splitlines():
    expected, name = line.split("  ", 1)
    pins[name] = expected
paths = {p.relative_to(root).as_posix() for p in (root / "files").rglob("*") if p.is_file()}
if len(pins) != 158 or paths != set(pins):
    raise SystemExit(f"Source inventory differs: {sorted(paths ^ set(pins))}")
for name, expected in pins.items():
    if digest(root / name) != expected:
        raise SystemExit(f"Content differs: {name}")
core = (root / "files/MAHI_Constitution_I-XLI_Consolidated.md").read_text(encoding="utf-8")
articles = re.findall(r"^## Article ([IVXL]+) ", core, re.M)
tens = ["", "X", "XX", "XXX", "XL"]
ones = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]
if articles != [tens[i // 10] + ones[i % 10] for i in range(1, 42)]:
    raise SystemExit("Article order differs")
print("Verified 158 public sources and Articles I through XLI")
if len(sys.argv) > 2:
    raise SystemExit("Expected at most one archive path")
if len(sys.argv) == 2:
    if digest(Path(sys.argv[1])) != "b73ec5525deeb2a24486679a9b069faf681622fe4cd89abdbc74012d4d3cd61d":
        raise SystemExit("Archive digest differs")
    print("Verified private archive digest")
