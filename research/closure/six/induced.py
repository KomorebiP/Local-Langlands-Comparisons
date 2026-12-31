"""Compare the Fourier-line assignment with minimal types for the 48 full-Swan rows.

We use exponents modulo 24 and F4 = F2[c], c = 2, c*c = 3 = c+1.
This check does not import the earlier Swan-six implementations.
"""
import csv
from collections import Counter
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "companion" / "supplement"
F = range(4)
c = 2


def mul(*args):
    x = 1
    for y in args:
        if not x or not y:
            return 0
        x = (x+y-2) % 3 + 1
    return x


def tr(x):
    return x >> 1


def sign(x):
    return 12*tr(x)


def norms(z):
    return int(z != 0)


def finite_rows():
    for a, i, j, tau in product(F, (0, 1), (0, 1), (0, 8, 16)):
        def residue(x):
            assert x
            return tau*(x-1) % 24
        def bil(x, y):
            return sign(mul(c,a,x,y))
        first = (bil(1,1)//2+12*i) % 24
        second = (bil(c,c)//2+12*j) % 24
        ell = (0, first, second, (first+second+bil(1,c)) % 24)
        lam = tuple((ell[mul(c,x)]+sign(mul(c,x,x,x)^mul(a,a,x))) % 24 for x in F)
        for x,y in product(F, repeat=2):
            assert (ell[x]+ell[y]-ell[x^y]-bil(x,y)) % 24 == 0
            err = sign(mul(a,x,y)^mul(c,x,y,x^y))
            assert (lam[x]+lam[y]-lam[x^y]-err) % 24 == 0

        def root(d, b, eta):
            """Tate phase for the centered quadratic induced from the twisted line."""
            z = c^d
            x = mul(a^b,z,z)
            norm = eta*tr(x)+12*(b*norms(x)+d*tr(x))
            return (-residue(z)-lam[x]-norm) % 24

        I = root(0,0,0)
        U = -lam[1] % 24
        D = (root(0,0,12)-I) % 24
        assert I == (-residue(c)-ell[a]) % 24
        assert U == (-ell[c]+sign(a^c)) % 24
        assert D == sign(mul(a,c,c))
        words = [I, U, D]
        for v in (6,18):
            cub = (root(0,1,v+12)-I) % 24
            alpha = tr(mul(a,c,c))
            g = tr(mul(a^1,c,c))
            h = 1+alpha+norms(a)+tr(a)
            assert cub == (12*h-v*g-ell[1]) % 24
            words.append(cub)
        for b,s in ((0,0),(0,12),(1,6),(1,18)):
            phase = root(1,b,s+12*(1+b))
            x = mul(c,a^b)
            split = residue(c)-ell[mul(c,x)]-s*tr(x)+12*b*norms(a^b)
            assert phase == split % 24
            words.append(phase)
        yield tuple(words)


def archived():
    with (ROOT / "swan-six-comparison.csv").open(newline="", encoding="utf-8") as file:
        eq = {}
        for r in csv.DictReader(file):
            if r["calculation"] == "leading":
                x = int(r["arithmetic_48"])
                assert x == int(r["split_48"]) and x%2 == 0
                eq[r["coordinate"],r["quartic"]] = x//2
    assert len(eq) == 192
    with (ROOT / "swan-six-unequal.csv").open(newline="", encoding="utf-8") as file:
        for r in csv.DictReader(file):
            if r["sw_R0"] == "24":
                yield (int(r["I_24"]),int(r["line_24"]),12*int(r["alpha"]),
                       int(r["cubic_i_24"]),int(r["cubic_minus_i_24"]),
                       *(eq[r["coordinate"],q] for q in ("R0","R1","Cplus","Cminus")))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    new = Counter(finite_rows())
    assert len(new) == 48 and new == Counter(archived())
    print("48 Fourier-line records, 192 full-Swan quartic phases, 48 distinct minimal types.")
