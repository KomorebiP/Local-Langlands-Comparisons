"""Reproduce the formal results using the pinned Lean toolchain and Python 3."""
from pathlib import Path
import argparse
import hashlib
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
LEAN = ROOT / "lean"
EVIDENCE = ROOT / "evidence"
AUDIT = LEAN / "Audit.lean"
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}


def run(args, cwd=LEAN):
    p = subprocess.run(args, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                       text=True, encoding="utf-8", errors="replace")
    if p.returncode:
        sys.exit(p.stdout)
    return p.stdout


def audit_source():
    names = []
    for src in sorted((LEAN / "BinaryLL").glob("*.lean")):
        ns = []
        for line in src.read_text(encoding="utf-8").splitlines():
            if line.startswith("namespace "):
                ns.append(line.split()[1])
            if ns and line == "end " + ns[-1]:
                ns.pop()
            found = re.match(r"^(?:@\[simp\] )?theorem ([^\s({:]+)", line)
            if found:
                names.append(".".join(ns + [found[1]]))
            if re.search(r"\b(sorry|admit|native_decide|sorryAx|axiom)\b", line):
                sys.exit(f"Review proof source at {src.name} {line}")
    return names, "import BinaryLL\n\n" + "".join("#print axioms " + name + "\n" for name in names)


def check():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", help="regenerate the audit list")
    parser.add_argument("--record", action="store_true", help="save build transcripts")
    parser.add_argument("--clean", action="store_true", help="run lake clean before building")
    args = parser.parse_args()
    version = run(["lean", "--version"])
    if "version 4.34.1," not in version:
        sys.exit("Expected Lean 4.34.1, found " + version)
    cert = run([sys.executable, "-B", "generate_certificate.py", "--check"], ROOT)
    cert += run([sys.executable, "-B", "check_degree_eight.py"], ROOT)
    cert += run([sys.executable, "-B", "check_wild675.py"], ROOT)
    cert += run([sys.executable, "-B", "check_wild288.py"], ROOT)
    cert += run([sys.executable, "-B", "check_boundary.py"], ROOT)
    cert += run([sys.executable, "-B", "check_induction.py"], ROOT)
    names, audit = audit_source()
    if args.refresh:
        AUDIT.write_text(audit, encoding="utf-8", newline="\n")
    if AUDIT.read_text(encoding="utf-8") != audit:
        sys.exit("Audit.lean does not list the current public theorems")
    if args.clean:
        run(["lake", "clean"])
    build = run(["lake", "build"])
    result = run(["lake", "env", "lean", "Audit.lean"])
    if "warning:" in build + result or "sorryAx" in build + result:
        sys.exit(build + result)
    deps = {}
    for name in names:
        match = re.search(r"'" + re.escape(name) +
                          r"' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])", result)
        if match is None:
            sys.exit("Missing dependency report for " + name + "\n" + result[:500])
        deps[name] = set((match[1] or "").split(", ")) - {""}
        if deps[name] - ALLOWED:
            sys.exit(f"Unexpected axiom for {name} {deps[name]}")
    files = sorted([*LEAN.rglob("BinaryLL/*.lean"), *LEAN.glob("*.lean"),
                    *ROOT.glob("data/*.csv"), ROOT/"generate_certificate.py",
                    ROOT/"verify.py", ROOT/"check_induction.py", ROOT/"check_boundary.py", LEAN/"lake-manifest.json",
                    ROOT/"check_degree_eight.py", ROOT/"check_wild675.py", ROOT/"check_wild288.py", LEAN/"lean-toolchain", LEAN/"lakefile.toml"])
    hashes = "".join(hashlib.sha256(p.read_bytes()).hexdigest() + "  " +
                     p.relative_to(ROOT).as_posix() + "\n" for p in files if ".lake" not in p.parts)
    summary = (f"{len(names)} public theorems checked across {len(list((LEAN/'BinaryLL').glob('*.lean')))} modules.\n"
               f"{sum(not d for d in deps.values())} public theorems use no axioms.\n"
               f"Axioms found {sorted(set().union(*deps.values()))}.\n"
               "Python regenerated both Swan-seven tables in Lean source and checked all three Swan-eight CSV files and the boundary and induction sums.\n")
    log = (version + cert + build + summary).replace(str(ROOT), ".")
    print(log)
    if args.record:
        EVIDENCE.mkdir(exist_ok=True)
        for f, value in [("build.txt", log), ("axioms.txt", result), ("formal.sha256", hashes)]:
            (EVIDENCE/f).write_text(value, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    check()
