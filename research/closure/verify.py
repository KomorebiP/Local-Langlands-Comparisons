"""Rebuild and replay the lower-layer modules and run all finite checks. Standard library only."""
import os, re, sys, subprocess, tempfile, shutil, argparse, hashlib
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

BASE=Path(__file__).resolve().parent
ROOT=BASE.parent
MODULES=["SwanTwo","SwanFive","Fourier"]

def run(args, cwd=ROOT, env=None):
    result=subprocess.run([str(x) for x in args],cwd=cwd,env=env,encoding='utf-8',
                          stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    if result.returncode:
        raise RuntimeError(str(args)+"\n"+result.stdout)
    return result.stdout.strip()

def lean(temp):
    dest=temp/".lake"/"build"/"lib"/"lean"
    dest.mkdir(parents=True)
    for f in [*MODULES,"KernelCheck"]:
        shutil.copyfile(BASE/(f+".lean"),temp/(f+".lean"))
    env=dict(os.environ,LEAN_PATH=str(dest))
    version=run(["lean","--version"],BASE)
    print(version,flush=True)
    if "4.24.0" not in version: raise ValueError("Select Lean 4.24.0")
    def build(m):
        out=run(["lean","-j2","-o",dest/(m+".olean"),m+".lean"],temp,env)
        if "sorryAx" in out or "warning:" in out: raise ValueError(out)
        return out
    with ThreadPoolExecutor(max_workers=2) as pool:
        for s in pool.map(build,MODULES):print(s,flush=True)
    replay=run(["lean","-j2","--run","KernelCheck.lean",*MODULES],temp,env)
    if "Kernel replay passed" not in replay: raise ValueError(replay)
    print(replay,flush=True)

def finite():
    jobs=["matrices.py","illustrations.py","four/chain.py","four/octic.py",
          "five/compare.py --companion companion/supplement/swan-five.csv",
          "six/induced.py","six/drop.py","six/quadratic.py","six/joint.py",
          "six/joint22.py","six/check.py"]
    for j in jobs:
        out=run([sys.executable,"-B",*("closure/"+j).split()])
        print(j, "passed",out.splitlines()[0] if not j.startswith("four") else "",flush=True)

def proof_pdf(temp):
    out=run(["tectonic","--keep-logs","--outdir",temp,"closure/LowerLayers.tex"])
    log=(temp/'LowerLayers.log').read_text(encoding='utf-8',errors='replace')
    if re.search(r'undefined references|undefined on input|Overfull|multiply defined|Underfull',log):
        raise ValueError(out)
    assert (temp/'LowerLayers.pdf').read_bytes().startswith(b'%PDF-')
    print("Tectonic build passed without box or reference warnings.")

def manifest():
    path=BASE/"SHA256SUMS.txt"
    if not path.exists():return
    for line in path.read_text(encoding="utf-8").splitlines():
        digest,name=line.split("  ",1)
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest()!=digest:raise ValueError(name)
    print("Lower-layer manifest passed.")

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--pdf",action="store_true")
    parser.add_argument("--finite-only",action="store_true")
    args=parser.parse_args()
    if not __debug__:raise RuntimeError("Assertions must be enabled")
    manifest()
    with tempfile.TemporaryDirectory() as tmp:
        if not args.finite_only:lean(Path(tmp))
        finite()
        if args.pdf:proof_pdf(Path(tmp))
