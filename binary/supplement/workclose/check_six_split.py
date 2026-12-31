"""Swan six, 28 one-self-twist families. Run python -B workclose/check_six_split.py.
Exact Laurent polynomials in t, X over Z for all Newton sums. A separate
binary-ring calculation checks the four finite digit lists modulo rho^7.
No CSVs, archived split formulas, or third-party packages are read.
"""
from collections import Counter
from itertools import product
from pathlib import Path
import runpy


def test(ok):
    if not ok:
        raise ValueError("identity failed")


class Poly(dict):
    """Integer Laurent monomial (power of t, power of X) -> coefficient."""
    def __add__(self, rhs):
        out = Counter(self)
        out.update(rhs if isinstance(rhs, Poly) else const(rhs))
        return Poly((k, n) for k, n in out.items() if n)
    __radd__ = __add__

    def __neg__(self):
        return Poly((k, -n) for k, n in self.items())

    def __sub__(self, rhs):
        return self + (-rhs)

    def __mul__(self, rhs):
        if not isinstance(rhs, Poly):
            rhs = const(rhs)
        out = Counter()
        for (i, j), n in self.items():
            for (k, ell), m in rhs.items():
                out[i+k, j+ell] += n*m
        return Poly((k, n) for k, n in out.items() if n)
    __rmul__ = __mul__

    def __pow__(self, n):
        test(n >= 0)
        out = const(1)
        for _ in range(n):
            out *= self
        return out

    def col(self, j):
        return Poly(((i, 0), n) for (i, k), n in self.items() if j == k)

    def bit(self):
        test(all(j == 0 and i >= 0 for (i, j) in self))
        return self.get((0, 0), 0) % 2


def const(n):
    return Poly({(0, 0): n}) if n else Poly()


def t(i):
    return Poly({(i, 0): 1})


X = Poly({(0, 1): 1})
x = t(1)*X


def trace_function(F):
    c = [F.col(8-i) for i in range(9)]
    test(c[0] == 1*t(0) and c[8] == t(-6) and not c[1])
    p = {-1: -c[7]*t(6), 0: const(8)}
    for k in range(1, 32):
        p[k] = -sum((c[i]*p[k-i] for i in range(1, min(k, 9))), Poly())
        if k <= 8:
            p[k] -= k*c[k]
    return lambda f: sum((n*t(i)*p[j] for (i, j), n in f.items()), Poly())


def newton(r, a, b, c):
    Z = X**4-a*t(-2)*X-t(-3)
    F = {1: Z**2-t(-4)*X,
         3: Z**2-b*t(-1)*X**2*Z-t(-3)*X**3,
         5: Z**2-t(-5)*X*(1+b*t(3)*Z+c*x)}[r]
    tr = trace_function(F)
    e = tuple((t(6-(3*j+3)//4)*F.col(j)).bit() for j in (1, 2, 4, 5))
    h = tuple((t(3*j//4)*F.col(8-j)).bit() for j in (2, 3, 4))
    test(e == {1:(0, a, 0, 0), 3:(0, a^b, 0, 0), 5:(1^b, c, 0, b)}[r])
    test(h == (b*(r == 3), b*(r == 5), 0))
    test(tr(X*x**2).bit() == h[1] and tr(X*x**3).bit() == 0)
    d = t(3)*Z
    if r == 1:
        test(tr(t(1)*Poly({(0, -1): 1})*Z).bit() == 1)
        test(tr(t(2)*Z).bit() == 0)
    if r != 5:
        test(tr(X*x*d).bit() == 0)
        test(tr(X*d).bit() == ((1^(a*b)) if r == 3 else 0))
    else:
        test([tr(X*d**i).bit() for i in range(3, 7)] == [b^c, b, 1, 0])


def mul(a, b):
    out = 0
    for i in range(7):
        if (a >> i) & 1:
            out ^= b << i
    return out & 127


def inv(a):
    test(a & 1)
    q = 1
    for _ in range(7):
        q = mul(q, a)
    test(mul(q, a) == 1)
    return q


def digits(z):
    test(z & 1)
    out = []
    for j in range(1, 7):
        if z & (1 << j):
            out.append(j)
            z = mul(z, inv(1 ^ (1 << j)))
    test(z == 1)
    return tuple(out)


def check_digits(b, c):
    xx = 0
    for _ in range(7):
        g = 1 ^ (b << 1) ^ (c*xx)
        xx = mul(4, inv(g))
    test(mul(xx, g) == 4)
    # x/rho must be evaluated by rho/g to retain the last digit.
    inputs = (g, 1 ^ mul(2, inv(g)), 1 ^ xx, 1 ^ mul(xx, inv(3)))
    expected = [
        ((), (1,), (2,), (2,3,4)),
        ((2,4,6), (1,3,4,5,6), (2,4,6), (2,3,5)),
        ((1,), (1,2,4), (2,3,4), (2,4)),
        ((1,2,6), (1,2,3,4,5), (2,3,5,6), (2,6))]
    test(tuple(map(digits, inputs)) == expected[2*b+c])


def graph():
    # Binary masks: degree-three cocycle, opposite pairing and normalization.
    for h in range(256):
        radical = all(((h >> ((i+3) % 8)) ^ (h >> ((i-3) % 8))) & 1 == 0
                       for i in range(8))
        test(radical == (h in [0, 85, 170, 255]))
    test(sum((-1)**i.bit_count() for i in range(16)) == 0)
    # At k=4 the upper crossed trace is the last coefficient of X^3.
    # D-A = +/-t^-2 e1 ell also yields ell(X^2 e1)=1.
    # Check the four equal-volume classes for both choices of kappa.
    for sign in (1, -1):   # kappa = sign * i
        real, imag = 0, 0
        for u, v in product(range(2), repeat=2):
            if u == v:
                real += (-1)**(u*v)
            else:
                imag -= sign*(-1)**(u*v)
        test((real, imag) == (0, -2*sign))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for the arithmetic checker.")
    for a in (0, 1):
        newton(1, a, 0, 0)
        for b in (0, 1):
            newton(3, a, b, 0)
    for b, c in product(range(2), repeat=2):
        newton(5, 0, b, c)
        check_digits(b, c)
    graph()
    print("10 companion polynomials, 4 unit expansions, 256 masks, 2 graph signs passed")
    mod = runpy.run_path(str(Path(__file__).resolve().parents[1] / "workdirect" / "scalar_six.py"))
    rows = Counter(r for r in mod["arithmetic"]() if r[0] == 1)
    test(len(rows) == sum(rows.values()) == 224)
    test(rows == Counter(mod["split_one"]()))
    print("224 distinct centered arithmetic and split tuples coincide without table input")

