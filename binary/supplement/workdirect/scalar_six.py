"""Independent arithmetic rows for Swan six via local Fourier transformation.

Run with Python 3.10+ and assertions enabled. No nonstandard packages or I/O
other than the reference CSVs at the final comparison. Exponents are mod 192.
"""
import csv
from collections import Counter
from itertools import product
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
PROBES = [(0, 0), (2, 0), (3, 0), (1, 0), (2, 1), (0, 1), (1, 1), (3, 1)]
QUARTICS = ["R0", "R1", "Cplus", "Cminus"]


def bit(a, n):
    return (a >> n) & 1


def chi(x, a, b):
    """Unit character on binary series modulo degree four."""
    assert x & 1
    return (48*a*(bit(x, 1)+2*bit(x, 2)) +
            96*b*(bit(x, 3) ^ (bit(x, 1) & bit(x, 2)))) % 192


def mul(x, y):
    """Carryless multiplication of binary polynomials."""
    result = 0
    while y:
        if y & 1:
            result ^= x
        x <<= 1
        y >>= 1
    return result


def power(x, k, mask):
    result = 1
    for _ in range(k):
        result = mul(x, result) & mask
    return result


def torsion_one(d, p, q, a):
    """Yield the one-dimensional type choices over each quadratic field."""
    r = 2*d+1
    mask = (1 << (r+1))-1
    # u as a series in pi, modulo pi^(r+1)
    u = 4 & mask

    def evaluate(poly):
        v = 0
        for i in reversed(range(poly.bit_length())):
            v = (mul(v, u) & mask) ^ bit(poly, i)
        return v

    for _ in range(r+2):
        g = (evaluate(q) ^ (evaluate(p) << 1)) & mask
        u = mul(4, power(g, 7, mask)) & mask
    assert mul(u, g) & mask == 4 & mask
    traces = [0, p << 1]
    for _ in range(2, r+2):
        traces.append((mul(traces[-1], p << 1) ^ mul(traces[-2], q << 1)) & 15)

    for digits in product(range(0, 192, 24), repeat=d):
        def unit(y):
            assert y & 1
            e = 0
            for i, value in enumerate(digits, start=1):
                if bit(y, i):
                    e += value
                    y = mul(y, power(1+(1 << i), 7, mask)) & mask
            for i in range(d+1, r+1):
                if bit(y, i):
                    e += 96*bit(traces[i+1], d+1)
            return e % 192

        if any((2*v-unit(1+(1 << (2*i)))) % 192
               for i, v in enumerate(digits, start=1)):
            continue

        def root(k, l):
            h = 3 if l else 2 if k & 1 else 1 if k else 0
            c = 1+2*(k & 1) if l else int(h != 0)
            index = max(r, 2*h)
            det = ((q << (index-r)) ^ (mul(c, p) << (index-h-d)) ^
                   (mul(c, c) << (index-2*h)))
            if h > d:
                arg = (evaluate(c) ^ (power(u, h-d-1, mask) << 1)) & mask
                lam = h*unit(g) + unit(arg)
            else:
                term = mul(mul(evaluate(c), power(u, d-h, mask)), power(g, 7, mask))
                lam = (d+1)*unit(g)+unit((1 ^ (term << 1)) & mask)
            correction = -48*k if h == 2 and h > d else 0
            return index, (96*bit(p, d)-lam-chi(det, k, l)+correction) % 192

        roots = [root((k+a) % 4, 1-l) for k, l in PROBES]
        yield roots, (-unit(g)) % 192, (unit(1 ^ u)+96*a) % 192, 0


def f4(a, b):
    """Digits 0, 1, omega, omega^2."""
    return 1+(a+b-2) % 3 if a and b else 0


def prod4(x, y):
    value = 0
    for i in range(4):
        for j in range(4-i):
            value ^= f4((x >> (2*i)) & 3, (y >> (2*j)) & 3) << (2*(i+j))
    return value


def conjugate(x):
    result = 0
    for i in range(4):
        a = (x >> (2*i)) & 3
        result |= f4(a, a) << (2*i)
    return result


def norm(x):
    v = prod4(x, conjugate(x))
    assert v & 170 == 0
    return sum(bit(v, 2*i) << i for i in range(4))


def cyclotomic(e):
    """Power of zeta_12 in the integral basis 1,z,z^2,z^3."""
    assert e % 16 == 0
    x = (1, 0, 0, 0)
    for _ in range((e // 16) % 12):
        a, b, c, d = x
        x = (-d, a, b+d, c)
    return x


def torsion_two():
    units = [x for x in range(256) if x & 3]
    enc = {}
    for i, j, k, l, v in product(range(4), range(4), range(2), range(2), range(3)):
        x = v+1
        for _ in range(i):
            x = prod4(x, 5)
        for _ in range(j):
            x = prod4(x, 9)
        x = prod4(x, 1+64*k+128*l)
        enc[x] = (48*i, 48*j, 96*k, 96*l, 64*v)
    assert sorted(enc) == units
    shifts = [{x: chi(norm(x), k, l) for x in units} for k, l in PROBES]
    for a, b, c, d, e in product(range(4), range(4), range(2), range(2), range(3)):
        if c == d == 0:
            continue
        row = {x: sum(s*t for s, t in zip(enc[x], (a, b, c, d, e))) % 192 for x in units}
        if [row[x] for x in units] >= [row[conjugate(x)] for x in units]:
            continue
        roots = []
        for shift in shifts:
            char = {x: (row[x]+shift[x]) % 192 for x in units}
            h = max(h for h in range(4) if any(char[x] for x in units
                    if (x-1) % (1 << (2*h)) == 0))
            terms = [cyclotomic(96*bit(x, 2*h+1)-char[x])
                     for x in units if x < (1 << (2*h+2))]
            total = tuple(sum(col) for col in zip(*terms))
            phase, = [j for j in range(0, 192, 16)
                      if tuple(v*(2**(h+1)) for v in cyclotomic(j)) == total]
            roots.append((2*h, (phase+96) % 192))
        yield roots, 96, 48*a, 96*c


def centered(torsion, data):
    roots, det, det1, det3 = data
    assert roots[0][0] == 6
    anchor = roots[0][1]
    assert (det+anchor) % 8 == 0
    for j in range(8//torsion):
        z = -(det+anchor)//8 + 24*j
        w = (anchor+6*z) % 192

        def pair(i, test_w=0):
            conductor, phase = roots[i]
            swan = 1 if i == 1 else 2 if i < 4 else 3
            return (swan*w+(6-conductor)*test_w+phase+conductor*(z+96)) % 192

        entries = [torsion, w]
        for i, test_w in enumerate([0, 0, -12, 12], start=4):
            entries.extend((18+roots[i][0], pair(i, test_w)))
        entries.extend((pair(1), (-det1) % 192, pair(2), pair(3), det3))
        yield tuple(entries)


def arithmetic():
    values = []
    # p,q are encoded as binary polynomials in u.
    choices = [(0, 1, 1, 4), (1, 1, 1, 2), (1, 2, 1, 2),
               (2, 1, 1, 1), (2, 1, 3, 1), (2, 2, 1, 2)]
    for d, p, q, n in choices:
        for a in range(n):
            rows = list(torsion_one(d, p, q, a))
            assert len(rows) == 2**d
            for data in rows:
                values.extend(centered(1, data))
    for data in torsion_two():
        values.extend(centered(2, data))
    assert len(values) == len(set(values)) == 504
    return values


def split_one():
    """Rebuild the 28 one-self-twist families from SixGraph.md alone."""
    m = [0, 96, -48, 48]
    y = [0, 0, -12, 12]

    def roots(n, a):
        assert a % n == 0
        return range((a % 192)//n, 192, 192//n)

    def row(w, conductors, phases, alpha, line, cubic):
        out = [1, w]
        for k, p in zip(conductors, phases):
            out.extend([k, p % 192])
        out.extend([(2*w+96*alpha) % 192, line % 192])
        out.extend((3*w+v) % 192 for v in cubic)
        return tuple(out+[0])

    for i in range(4):
        a, s = i//2, m[i]
        for w in roots(4, 96*a):
            for p in roots(2, w+2*y[i]):
                conductors = [22]*4
                phases = [w+2*y[j]+s-m[j] for j in range(4)]
                conductors[i], conductors[i ^ 1] = 19, 20
                phases[i], phases[i ^ 1] = p, 2*w+96+4*y[i ^ 1]
                yield row(w, conductors, phases, 0, 96*a, [96, 96])

    for a, b in product(range(2), repeat=2):
        i = 2*a
        s = m[i]
        I = 96*(1+a+a*b)
        for L, w in product(roots(2, 96*a*(1-b)-b*I), roots(4, I)):
            for p in roots(2, 3*w+6*y[i]-b*L):
                conductors = [22]*4
                phases = [w-L+(1-b)*m[j]+2*y[j]+s-m[j] for j in range(4)]
                conductors[i:i+2] = [21, 21]
                phases[i:i+2] = [p, p+3*(y[i+1]-y[i])+(1-b)*s+(2*b-1)*L]
                yield row(w, conductors, phases, 0, 96*(a+b), [96*(1+b)]*2)

    for b, c in product(range(2), repeat=2):
        for I in roots(4, 96*b):
            for w in roots(4, I):
                for p in roots(2, w+(b+2*c)*I):
                    phases = [p, p+96*c]
                    phases.extend(p+y[j]+((1+b+c) % 2)*m[j]+(1-2*b)*I+96*b*c
                                  for j in [2, 3])
                    cubic = [2*I+(b-1)*v+96*(1+(1-b)*c) for v in [48, -48]]
                    yield row(w, [23]*4, phases, 1+b, 2*I+96*b*(1+c), cubic)


def reference():
    """Use the split column of the normalized table, never its arithmetic column."""
    def load(name):
        with (BASE / f"swan-six-{name}.csv").open(encoding="utf-8-sig") as f:
            return list(csv.DictReader(f))
    unequal = {r["coordinate"]: r for r in load("unequal")}
    normalized = {(r["coordinate"], r["quartic"]): r for r in load("comparison")}
    assert len(unequal) == 98 and len(normalized) == 392
    result = []
    for row in load("centered"):
        name = row["coordinate"]
        u = unequal[name]
        w = int(row["W_192"])
        assert (4*w - 8*int(u["I_24"])) % 192 == 0
        assert (2*int(u["line_24"])-12*int(u["B"])) % 24 == 0
        values = [int(row["torsion"]), w]
        for label in QUARTICS:
            q = normalized[name, label]
            s, v = int(row["sw_"+label]), int(row[label+"_192"])
            assert s == int(q["pair_swan"]) == int(u["sw_"+label])
            d = q["divide_by_quartic"]
            part = int(row[d+"_192"]) if d else 0
            corrected = int(q["power"])*v-part-int(q["divide_by_standard_power"])*w
            assert (corrected-4*int(q["split_48"])) % 192 == 0
            values.extend((s, v))
        values.extend([(2*w+96*int(u["alpha"])) % 192, 8*int(u["line_24"]),
                       (3*w+8*int(u["cubic_i_24"])) % 192,
                       (3*w+8*int(u["cubic_minus_i_24"])) % 192, 96*int(u["C"])])
        assert list(map(int, [row[k+"_192"] for k in
               ["D", "line", "cubic_i", "cubic_minus_i"]])) == values[-5:-1]
        result.append(tuple(values))
    return result


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    rows = arithmetic()
    assert Counter(r for r in rows if r[0] == 1) == Counter(split_one())
    print("Direct comparison before opening CSVs: 224 rows with self-twist order one")
    assert Counter(rows) == Counter(reference())
    print("Equal centered multisets:", len(rows), "rows,", 4*len(rows), "quartic pairs")
    print("By self-twist order and sorted pair Swan exponents:")
    for shape, count in sorted(Counter((r[0], tuple(sorted(r[2:10:2]))) for r in rows).items()):
        print(*shape, count)
