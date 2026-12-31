"""Check a distributed preprint directory using only the standard library."""
from hashlib import sha256
from pathlib import Path

root = Path(__file__).resolve().parent
lines = (root / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines()
for line in lines:
    expected, name = line.split("  ", 1)
    path = (root / name).resolve()
    if not path.is_relative_to(root) or not path.is_file() or sha256(path.read_bytes()).hexdigest() != expected:
        raise SystemExit("Check failed for " + name)
print(f"SHA-256 matches for {len(lines)} files.")
