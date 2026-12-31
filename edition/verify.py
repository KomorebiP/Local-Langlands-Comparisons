"""Verify shipped bytes, regenerate the finite inputs, and check shared Lean sources."""
import csv
import subprocess
import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path

root = Path(__file__).resolve().parents[1]
binary = root / 'binary'
pub = binary / 'publication'
supp = binary / 'supplement'

def inventory(directory, manifest):
    lines = (directory / manifest).read_text(encoding='utf8').splitlines()
    for row in lines:
        expected, name = row.split('  ', 1)
        path = (directory / name).resolve()
        if not path.is_relative_to(directory) or sha256(path.read_bytes()).hexdigest() != expected:
            raise SystemExit('Digest mismatch for ' + str(path))
    print(manifest, len(lines), 'digests verified', flush=True)

def run(path, *args):
    subprocess.run([sys.executable, '-B', str(path), *args], check=True, cwd=path.parent)

if __name__ == '__main__':
    if not __debug__:
        sys.exit('Run without Python optimization to enable the arithmetic assertions.')
    inventory(root, 'edition/SHA256SUMS.txt')
    inventory(root / 'publication', 'SHA256SUMS.txt')
    inventory(pub, 'evidence/formal.sha256')
    run(root / 'research/collection/verify.py', '--inventory-only')
    run(binary / 'check_files.py')
    for f in sorted(supp.glob('work*/*.lean')):
        assert f.read_bytes() == (pub / 'lean/BinaryLL' / f.name).read_bytes(), f
    run(supp / 'worktower/assemble.py', '--check')
    for file in ['worklocal/check_local.py', 'worklocal/monomial.py', 'worklocal/certify.py',
                 'worktower/verify_tower.py', 'worktower/equations.py']:
        run(supp / file)
    with (supp / 'worktower/tower.csv').open(encoding='utf8', newline='') as data:
        rows = list(csv.DictReader(data))
    counts = Counter(r['branch'] for r in rows)
    weights = Counter()
    labels = {}
    for r in rows:
        branch = r['branch']
        weights[branch] += int(r['orbit_size'])
        label = tuple(r[k] for k in ('H1', 'H3', 'H5', 'H7', 'H9'))
        assert labels.setdefault(label, branch) == branch
    assert counts == {'quartic': 84, 'weak': 30}
    assert weights == {'quartic': 352, 'weak': 66}
    assert len(labels)==11
    run(supp / 'worktower/expand.py')
    print('Verified 38 labels, 114 representatives, 418 pairs. The product identities use the written proof.')
