"""Verify the illustrated base release and the separate rank-change extension."""
from pathlib import Path
import argparse
import hashlib
import tempfile
import re
import sys
import verify

ROOT=verify.ROOT
new=["four/fieldcheck.py","six/weakcheck.py","six/rankcheck.py"]

def extra():
    for name in new:
        print(name,verify.run([sys.executable,"-B","closure/"+name]),flush=True)

def check():
    sums=verify.BASE/"EXTENSION-SHA256.txt"
    if sums.is_file():
        for row in sums.read_text(encoding="utf8").splitlines():
            h,n=row.split("  ",1)
            if hashlib.sha256((ROOT/n).read_bytes()).hexdigest()!=h:
                raise ValueError(n)
        print("Extension hashes checked.",flush=True)

def article(dest):
    out=verify.run(["tectonic","--keep-logs","--outdir",dest,"closure/RankChange.tex"])
    log=(dest/"RankChange.log").read_text(encoding="utf8",errors="replace")
    if re.search("undefined references|undefined on input|Overfull|multiply defined|Underfull",log):
        raise ValueError(out)
    assert (dest/"RankChange.pdf").read_bytes().startswith(b"%PDF-")
    print("Rank change PDF built without box or reference warnings.",flush=True)

if __name__=="__main__":
    if not __debug__:raise RuntimeError("enable assertions")
    parser=argparse.ArgumentParser()
    parser.add_argument("--pdf",action="store_true")
    parser.add_argument("--new-finite-only",action="store_true")
    args=parser.parse_args()
    if args.new_finite_only:
        extra()
    else:
        verify.manifest()
        check()
        with tempfile.TemporaryDirectory() as tmp:
            verify.MODULES.extend(["Assembly","ChangeBounds","TwoPoints"])
            verify.lean(Path(tmp))
            verify.finite()
            extra()
            if args.pdf:
                verify.proof_pdf(Path(tmp))
                article(Path(tmp))
