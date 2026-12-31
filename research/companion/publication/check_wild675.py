"""Recompute the two centered lifts of each Wild675.lean row.

The sign_P fields are the correction signs of S84-arithmetic (1), with
an empty cell at a collision. W30_k is the exponent of exp(2 pi i / 30)
in S84-coincident (6) for the corresponding collision and tame label k.
All prime values of the tame lines are one. The lift is the sign bit of
the determinant-one quadratic before its tame twist.
"""

import csv
from functools import lru_cache, reduce
from io import StringIO
from itertools import product
from operator import xor
from pathlib import Path
import sys


FILE = Path(__file__).resolve().parent / "data" / "wild-quadratic.csv"
MASKS = (2, 3, 7, 11, 13, 19, 25, 31)
REPS = (1, 3, 7)


def remainder(a, b):
    while a.bit_length() >= b.bit_length():
        a ^= b << (a.bit_length() - b.bit_length())
    return a


def mul(a, b):
    return remainder(reduce(xor, (a << i for i in range(4) if b >> i & 1), 0), 19)


def sq(a):
    return mul(a, a)


def trace(a):
    b = a ^ sq(a)
    c = b ^ sq(sq(b))
    assert c in (0, 1)
    return c


def multiply(xs):
    return reduce(mul, xs, 1)


def inv(a):
    assert a
    return multiply((sq(a), sq(sq(a)), sq(sq(sq(a)))))


def value(mask, d):
    x = 0
    for i in reversed(range(mask.bit_length())):
        x = mul(x, d) ^ (mask >> i & 1)
    return x


def matrix_product(a, b):
    return [[reduce(xor, (mul(x, y) for x, y in zip(row, col)))
             for col in zip(*b)] for row in a]


def matrix_trace(a):
    return reduce(xor, (row[i] for i, row in enumerate(a)))


def solve_inverse(a):
    """Invert over F16 by row operations, independently of polynomial derivatives."""
    n = len(a)
    rows = [r + [int(i == j) for j in range(n)] for i, r in enumerate(a)]
    for j in range(n):
        i = next(i for i in range(j, n) if rows[i][j])
        rows[j], rows[i] = rows[i], rows[j]
        scale = inv(rows[j][j])
        rows[j] = [mul(scale, x) for x in rows[j]]
        for i in range(n):
            if i != j:
                rows[i] = [x ^ mul(rows[i][j], y) for x, y in zip(rows[i], rows[j])]
    assert all(row[i] == int(i == j) for j, row in enumerate(rows) for i in range(n))
    return [row[n:] for row in rows]


@lru_cache(None)
def disjoint_terms(mask, d):
    """Read the two split signs on multiplication by X in F16[X]/P."""
    p = value(mask, d)
    if not p:
        return None
    derivative = value((mask & 0b1010) >> 1, d)
    arithmetic = mul(derivative, inv(p))
    n = mask.bit_length() - 1
    b = [[int(i == j + 1) if j < n - 1 else mask >> i & 1
          for j in range(n)] for i in range(n)]
    shifted = [[x ^ (d if i == j else 0) for j, x in enumerate(row)]
               for i, row in enumerate(b)]
    inverse = solve_inverse(shifted)
    forward = mul(d, sq(matrix_trace(inverse)))
    reverse = matrix_trace(matrix_product(b, matrix_product(inverse, inverse)))
    assert forward ^ reverse == arithmetic
    return arithmetic, forward, reverse


def correction(mask, d, z):
    terms = disjoint_terms(mask, d)
    if terms is None:
        return ""
    a, f, b = (trace(mul(z, t)) for t in terms)
    assert a == f ^ b
    return 1 - 2*a


POW = tuple(multiply([2]*i) for i in range(15))
INDEX = {x: i for i, x in enumerate(POW)}


@lru_cache(None)
def differences(d, z):
    c = [d ^ POW[(INDEX[d] << j) % 15] for j in range(1, 4)]
    g = multiply(c)
    total = reduce(xor, map(inv, c))
    # Use the two separate split signs of S84-coincident (5).
    a = b = 0
    dx, zx = d, z
    for _ in range(3):
        dx, zx = sq(dx), sq(zx)
        scale = mul(d, inv(sq(d ^ dx)))
        a ^= trace(mul(scale, z))
        b ^= trace(mul(scale, zx))
    sign = trace(mul(z, total))
    assert a ^ b == sign
    return sign, INDEX[g], a, b


def collision(d, i, j, r, k):
    z = POW[i]
    bit, log_g, a, b = differences(d, z)
    arithmetic = (15*(r + bit) - 2*(8*j + k)*(i + 2*log_g)) % 30
    # Equation (5), keeping the two prime signs and the two factors
    # of xi_d(-s) separate. Its value is the same for either sign.
    ell = (15*r + 2*((8*j) % 15)*i) % 30
    assert 2*ell % 30 == 2*j*i % 30
    for xi in (0, 1):
        alpha_t = 15 + ell + 15*xi + 2*j*log_g + 15*a
        dual_b = 15 + 15*xi + 15*b - 2*k*INDEX[mul(z, sq(POW[log_g]))]
        assert (dual_b - alpha_t) % 30 == arithmetic
    return arithmetic


def build():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    assert POW == (1, 2, 4, 8, 3, 6, 12, 11, 5, 10, 7, 14, 15, 13, 9)
    assert all(mul(x, inv(x)) == 1 for x in range(1, 16))
    assert MASKS == tuple(p for p in range(2, 32)
                          if all(remainder(p, b) for b in range(2, 1 << ((p.bit_length()-1)//2 + 1))))
    output = StringIO(newline="")
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(["row", "lift", "d_exp", "d_F16", "z_exp", "z_F16",
                     "delta_exp", "chi_exp", "orbit_mask",
                     *[f"sign_{p}" for p in MASKS], *[f"W30_{k}" for k in range(15)]])
    acted, keys, seen = set(), set(), set()
    for row in range(675):
        orbit, rem = divmod(row, 225)
        i, j = divmod(rem, 15)
        lead = REPS[orbit]
        d, z = POW[lead], POW[i]
        mask, = [p for p in MASKS if not value(p, d)]
        signs = [correction(p, d, z) for p in MASKS]
        assert signs.count("") == 1 and signs[MASKS.index(mask)] == ""
        phases = [[collision(d, i, j, r, k) for k in range(15)] for r in range(2)]
        assert all((a-b) % 30 == 15 for a, b in zip(*phases))
        assert (phases[0][1]-phases[0][0]) % 30 == -2*(i+2*differences(d,z)[1]) % 30
        for h in range(4):
            power, dual = 2**h, 2**((-h) % 4)
            l2, i2, j2 = lead*power % 15, i*power % 15, j*dual % 15
            assert (l2, i2, j2) not in acted
            acted.add((l2, i2, j2))
            assert [correction(p, POW[l2], POW[i2]) for p in MASKS] == signs
            for r, k in product(range(2), range(15)):
                assert collision(POW[l2], i2, j2, r, k*dual % 15) == phases[r][k]
        for r in range(2):
            keys.add((row, r))
            # Read the row back using the three observed phases and drop
            # orbit. The inverse has the constants used in WildLift.lean.
            arg = INDEX[d ^ int(orbit == 1)]
            assert arg == (1,14,7)[orbit]
            square_line = -2*j*arg % 15
            u, v = phases[r][:2]
            observed = (mask, square_line, u, v)
            assert observed not in seen
            seen.add(observed)
            assert (u-v) % 2 == 0
            iz = ((u-v)//2 - 2*(0,13,14)[orbit]) % 15
            dj = square_line * (7,8,1)[orbit] % 15
            bit = (u % 2) ^ differences(d,POW[iz])[0]
            assert (iz,dj,bit) == (i,j,r)
            writer.writerow([row, r, lead, d, i, z, j, 8*j % 15, mask, *signs, *phases[r]])
    assert acted == {(l, i, j) for l, i, j in product(range(15), repeat=3) if 4*l % 15 != l}
    assert len(keys) == len(seen) == 1350
    print("PASS centered inverse from conductor orbit, squared line and two matched phases.")
    print("PASS 675 Wild675 labels, 2700 conjugates, 1350 centered lifts.")
    print("PASS 9450 disjoint signs, 20250 collision phases and all four Frobenius transports.")
    return output.getvalue().encode("ascii")


if __name__ == "__main__":
    table = build()
    if sys.argv[1:] == ["--write"]:
        FILE.write_bytes(table)
    elif sys.argv[1:]:
        raise SystemExit("Use --write to regenerate or no arguments to verify")
    if FILE.read_bytes() != table:
        raise SystemExit("wild-quadratic.csv differs from the recomputed table")
    print("PASS all 1350 wild-quadratic.csv rows byte for byte.")
