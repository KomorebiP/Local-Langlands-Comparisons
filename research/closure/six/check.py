"""Verify the reconstruction in Six.md directly on the archived exponent tables."""
import csv
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "companion" / "supplement"
Q = ("R0", "R1", "Cplus", "Cminus")


def rows(kind):
    with (ROOT / f"swan-six-{kind}.csv").open(encoding="utf-8", newline="") as file:
        yield from csv.DictReader(file)


def audit():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    families = {r["coordinate"]: r for r in rows("unequal")}
    tests = {(r["coordinate"], r["quartic"]): r for r in rows("comparison")}
    assert len(families) == 98 and len(tests) == 392
    assert sum(1 for _ in rows("unequal")) == 98
    assert sum(1 for _ in rows("comparison")) == 392
    lifts = defaultdict(set)
    recordings = set()
    for x in rows("centered"):
        coord = x["coordinate"]
        f = families[coord]
        torsion = int(f["torsion"])
        assert torsion == int(x["torsion"])
        w = int(x["W_192"])
        assert 4*w % 192 == 8*int(f["I_24"])
        ss = tuple(int(x["sw_"+j]) for j in Q)
        pp = tuple(int(x[j+"_192"]) for j in Q)
        for test, sw, phase in zip(Q, ss, pp):
            cert = tests[coord, test]
            assert int(f["sw_"+test]) == int(cert["pair_swan"]) == sw
            assert cert["split_label"] == x["split_label"]
            phase *= int(cert["power"])
            phase -= w*int(cert["divide_by_standard_power"])
            if other := cert["divide_by_quartic"]:
                phase -= int(x[other+"_192"])
            assert phase % 192 == 4*int(cert["arithmetic_48"]) == 4*int(cert["split_48"])
        lifts[coord].add((w, pp))
        line = int(x["line_192"])
        q = (int(x["cubic_i_192"])-3*w) % 192
        recordings.add((w, line, q, ss, pp))
        assert line == 8*int(f["line_24"]) and q == 8*int(f["cubic_i_24"])
        assert line % 48 == q % 48 == 0
        b = (line//48) % 2
        c = int(ss[0] == 24)
        assert all((s == 24) == bool(c) for s in ss)
        # Eliminate the D column and the second cubic.
        if c:
            assert (pp[1]-pp[0]) % 96 == 0
            a = (b + (pp[1]-pp[0])//96) % 2
        else:
            a = (b + q//48) % 2
        assert 2*q % 192 == 96*((b+c+a*(1+c)) % 2)
        assert (a,b,c) == tuple(int(f[j]) for j in ("alpha", "B", "C"))
        assert (2*w+96*a) % 192 == int(x["D_192"])
        minus = (q+96*(a+c)) % 192
        assert minus == 8*int(f["cubic_minus_i_24"])
        assert (3*w+minus) % 192 == int(x["cubic_minus_i_192"])
    assert len(recordings) == 504 and set(lifts) == set(families)
    assert Counter(len(v) for v in lifts.values()) == {4: 70, 8: 28}
    for name, group in lifts.items():
        w, pp = next(iter(group))
        ss = [int(families[name]["sw_"+j]) for j in Q]
        orbit = {((w+6*z) % 192, tuple((p+s*z) % 192 for p,s in zip(pp,ss)))
                 for z in range(0,192,24)}
        assert group == orbit
    print("98 orbits, 392 normalized entries, 504 distinct seven-test records")
    print("Recovered D, the other cubic and both upper bits on every lift.")


if __name__ == "__main__":
    audit()
