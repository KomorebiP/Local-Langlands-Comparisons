"""Finite wild-quartic census, disjoint characters and relative phases.

The row index is zero based, following WildQuartic.kinds, then lexicographic
in (z,delta), (h,p,delta), (z,j) within each induced stratum, (delta,H).
F4 digits use 0,1,2,3 for 0,1,d,d^2 with d=alpha^5 in F16. The induced
z and tame j are exponents relative to alpha. delta_exp gives the exponent
of delta(d) in cube roots. H4_* gives exponents in fourth roots. The first
four character columns evaluate 1+T, 1+dT, 1+T^3, 1+dT^3 respectively.

For lift r the rel8 columns are exponents relative to an unspecified
reference lift in that family, under a ground twist with prime value
zeta_8^r. No absolute coincident phase or choice of reference is tested.
"""

import csv
import sys
from collections import Counter
from io import StringIO
from itertools import product
from pathlib import Path


FILE = Path(__file__).resolve().parent / "data" / "wild-quartic.csv"
MASKS = (2, 3, 11, 13, 19, 25, 31)
KINDS = ("one", "twoTorsionOne", "twoRepeated", "twoFull", "three")
FAMILIES = (9, 27, 18, 90, 144)
LIFTS = (4, 4, 2, 2, 4)
EXPONENTS = ((10, 24, 24), (12, 24, 22), (12, 24, 20),
             (12, 24, 24), (14, 28, 28))
NZ = (1, 2, 3)
UNIT = (0, 0, 0)
GEN = ((1, 0, 0), (2, 0, 0), (0, 0, 1), (0, 0, 2))


def mul(x, y):
    return 0 if not x or not y else 1 + (x+y-2) % 3


def trace(x):
    return x ^ mul(x, x)


def jet_product(x, y):
    a, b, c = x
    u, v, w = y
    return a ^ u, b ^ v ^ mul(a, u), c ^ w ^ mul(a, v) ^ mul(b, u)


def jet(mask):
    v = a = b = c = 0
    for i in reversed(range(5)):
        v, a, b, c = (mul(2, v) ^ ((mask >> i) & 1), mul(2, a) ^ v,
                      mul(2, b) ^ a, mul(2, c) ^ b)
    if v:
        return tuple(mul(mul(v, v), x) for x in (a, b, c))
    return None


def coordinates(generators):
    result = {}
    for powers in product(range(4), range(4), range(2), range(2)):
        x = UNIT
        for g, n in zip(generators, powers):
            for _ in range(n):
                x = jet_product(x, g)
        assert x not in result
        result[x] = powers
    assert len(result) == 64
    return result


def character_table():
    probes = [jet(p) for p in MASKS]
    assert jet(7) is None and None not in probes
    assert probes[:4] == [(3, 0, 0), (2, 0, 0), (1, 1, 3), (1, 1, 2)]
    coords = coordinates(GEN)
    assert coordinates(probes[:4]).keys() == coords.keys()
    result = {}
    for h in product(range(4), range(4), (0, 2), (0, 2)):
        values = {x: sum(a*b for a, b in zip(h, w)) % 4 for x, w in coords.items()}
        assert all(values[jet_product(x, y)] == (values[x]+values[y]) % 4
                   for x in coords for y in coords)
        assert tuple(values[x] for x in GEN) == h
        result[h] = tuple(values[x] for x in probes)
    assert len({v[:4] for v in result.values()}) == 64
    primitive = [h for h in result if any(h[2:])]
    assert len(primitive) == len({result[h][:4] for h in primitive}) == 48
    for s in range(4):
        h = linear(s)
        assert result[h] == tuple(2*trace(mul(s, x[0])) for x in probes)
    return result, primitive


def linear(s):
    return 2*trace(s), 2*trace(mul(2, s)), 0, 0


def induced_signs(power, i):
    # Direct F16 trace of z P'(d)/P(d), using ordinary polynomial
    # values instead of the F4 jet coordinates or the relative trace.
    for mask in MASKS:
        value = derivative = 0
        for n in range(5):
            if mask & (1 << n):
                value ^= power[5*n % 15]
                if n % 2:
                    derivative ^= power[5*(n-1) % 15]
        assert value
        bit = 0
        if derivative:
            e = i + power.index(derivative) - power.index(value)
            for j in range(4):
                bit ^= power[(e << j) % 15]
        assert bit in (0, 1)
        yield 2*bit


def induced_labels():
    # alpha^4 = alpha+1. The table also checks the fixed-pair model
    # for the count by contact label, without identifying its p values.
    power = [1]
    for _ in range(14):
        x = power[-1]
        power.append((x << 1) ^ (19 if x & 8 else 0))
    assert power == [1, 2, 4, 8, 3, 6, 12, 11, 5, 10, 7, 14, 15, 13, 9]
    sub = (0, 1, power[5], power[10])
    pairs = Counter()
    reps = []
    acted = set()
    for i, j in product(range(15), repeat=2):
        u, v = 4*i % 15, 4*j % 15
        if i < j and sorted((u, v)) == [i, j]:
            pairs[sub.index(power[i] ^ power[j])] += 1
        if 15*i+j < 15*u+v:
            assert not {(i, j), (u, v)} & acted
            acted.update(((i, j), (u, v)))
            s = sub.index(power[i] ^ power[u])
            assert (s == 0) == (i in (0, 5, 10))
            assert j % 3 == v % 3
            signs = tuple(2*trace(mul(s, jet(p)[0])) for p in MASKS)
            assert signs == tuple(induced_signs(power, i)) == tuple(induced_signs(power, u))
            contact = sub.index(power[i]) if i == u else ""
            reps.append((i, j, s, contact))
    assert pairs == {1: 3, 2: 3, 3: 3}
    assert len(acted) == 216 and len(reps) == 108
    return reps


def labels(primitive):
    # Kind index, residual Swan, delta, F4 z, contact h, p, F16 z and
    # j exponents, linear sign coefficient s, character on GEN.
    for z, delta in product(NZ, range(3)):
        yield 0, 1, delta, z, "", "", "", "", 0, linear(0)
    for h, p, delta in product(NZ, NZ, range(3)):
        # (X^2+h)^2 has zero X^2 coefficient even at nonzero contact.
        yield 1, 2, delta, "", h, p, "", "", 0, linear(0)
    reps = induced_labels()
    for k in (2, 3):
        for i, j, s, contact in reps:
            if (k == 2) == (s == 0):
                yield k, 2, j % 3, "", contact, "", i, j, s, linear(s)
    for delta, h in product(range(3), primitive):
        yield 4, 3, delta, "", "", "", "", "", "", h


def exponents(k, a, contact):
    def quadratic(hit):
        residual = max(4, 2*a)
        if hit and k in (1, 2):
            residual -= k
        return 2*(8+residual)

    line = 2*(4+a)
    assert (line, quadratic(False), quadratic(True)) == EXPONENTS[k]
    return line, *(quadratic(contact == b) for b in NZ)


def panel(k, powers):
    n = LIFTS[k]
    values = [tuple(r*e % 8 for e in powers) for r in range(8)]
    assert len({v[0] for v in values}) == (2 if k == 1 else n)
    for i, j in product(range(8), repeat=2):
        assert (values[i] == values[j]) == (i % n == j % n)
    for r, v in enumerate(values):
        chosen = v[powers.index(22)] if k == 1 else v[0]
        recovered = (chosen//2 if k == 0 else chosen//4 if k in (2, 3)
                     else (3*(chosen//2)) % 4)
        assert recovered == r % n
    return values[:n]


def build():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    values, primitive = character_table()
    families = list(labels(primitive))
    assert len(set(families)) == len(families) == 288
    assert Counter(x[0] for x in families) == dict(enumerate(FAMILIES))
    output = StringIO(newline="")
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(["row", "lift", "kind", "a", "torsion_K", "delta_exp",
                     "z_F4", "contact_F4", "p_F4", "z16_exp", "j16_exp", "s_F4",
                     "H4_T", "H4_dT", "H4_T3", "H4_dT3",
                     *[f"H4_{p}" for p in MASKS],
                     "sw_line", "sw_q1", "sw_qd", "sw_qd2",
                     "rel8_line", "rel8_q1", "rel8_qd", "rel8_qd2"])
    counts = Counter()
    for row, label in enumerate(families):
        k, a, delta, z, contact, p, i, j, s, h = label
        powers = exponents(k, a, contact)
        for r, relative in enumerate(panel(k, powers)):
            counts[k] += 1
            writer.writerow([row, r, KINDS[k], a, 4//LIFTS[k], delta, z, contact, p,
                             i, j, s, *h, *values[h], *powers, *relative])
    assert counts == dict(enumerate((36, 108, 36, 180, 576)))
    print("PASS 288 families, 936 centered lifts, 108 induced Frobenius orbits.")
    print("PASS 48 primitive characters separated by four probes, seven disjoint values.")
    print("PASS relative lift recovery, including exponent 22 in 27 families.")
    return output.getvalue().encode("ascii")


if __name__ == "__main__":
    table = build()
    if sys.argv[1:] == ["--write"]:
        FILE.write_bytes(table)
    elif sys.argv[1:]:
        raise SystemExit("Use --write to regenerate or no arguments to verify")
    if FILE.read_bytes() != table:
        raise SystemExit("wild-quartic.csv differs from the recomputed table")
    print("PASS all 936 wild-quartic.csv rows byte for byte.")
