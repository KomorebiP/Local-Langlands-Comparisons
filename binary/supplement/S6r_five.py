"""Exact split-side checks for S6r-five.md. Run with Python 3.10 or later."""
from collections import Counter
from itertools import permutations, product


def check_polynomial(b, c):
    # Entries of ZI-B are zero or signed monomials. Record (t exponent, Z exponent).
    entries = {}
    for shift, mask in ((-6, 255), (-5, 3), (-4, b), (-3, c), (0, 255)):
        for j in range(8):
            if mask >> j & 1:
                entries[(j + shift) % 8, j] = ((j + shift) // 8, int(shift == 0))
    det = Counter()
    for p in permutations(range(8)):
        if any((p[j], j) not in entries for j in range(8)):
            continue
        a, z = map(sum, zip(*(entries[p[j], j] for j in range(8))))
        parity = sum(p[i] > p[j] for i in range(8) for j in range(i+1, 8))
        det[6 + a, z] += (-1)**(parity + 8 - z)
    expected = Counter({(6, 8): 1, (3, 4): -2, (0, 0): 1,
                        (1, 1): b-1, (4, 5): -b, (2, 2): -c})
    assert det == expected, (det, expected)


def rotate(x, k):
    return ((x << (k % 8)) | (x >> ((-k) % 8))) & 255


def f(x, y):
    return (rotate(x, -3) & y).bit_count() % 2


def masks():
    # Upper invariant vector v, basis A(e)v for e even modulo all even.
    E = [x for x in range(256) if not x & 170]
    O = [x for x in range(256) if not x & 85]
    reps = [x for x in E if x < (x ^ 85)]
    def rep(x):
        return min(x, x ^ 85)
    def action(x, e):
        h = x ^ e
        return rep(h & 85), (-1)**(f(x, e) + f(h & 85, h & 170))
    v0 = [int(x == 0) for x in reps]
    def on_vector(x, v):
        w = [0] * 8
        for j, e in enumerate(reps):
            k, sign = action(x, e)
            w[reps.index(k)] += sign * v[j]
        return w
    assert all(on_vector(o, v0) == v0 for o in O)
    assert all(on_vector(e, [1] * 8) == [1] * 8 for e in E)
    assert sum((-1)**f(x, x) * on_vector(x, v0)[0] for x in range(256)) == 16
    assert sum(on_vector(e, v0)[0] for e in E) == 2
    # sqrt(8) times the rotation intertwiner in this basis.
    columns = [on_vector(rotate(e, 1), [1]*8) for e in reps]
    def rotation(v):
        return [sum(columns[i][j]*v[i] for i in range(8)) for j in range(8)]
    assert rotation(v0) == [1] * 8
    assert rotation(rotation(v0)) == [8 * x for x in v0]
    for j in range(8):
        v = [int(i == j) for i in range(8)]
        for x in range(256):
            assert rotation(on_vector(x, v)) == on_vector(rotate(x, 1), rotation(v))


# Matrix arithmetic over F_2[t,t^-1] using (target,source,exponent) triples.
def matrix_product(A, B):
    out = set()
    for i, j, a in A:
        for k, h, b in B:
            if j == k:
                out.symmetric_difference_update({(i, h, a + b)})
    return out


def field_signs(b, c):
    B = {((i+j) % 8, i, (i+j)//8)
         for j, mask in ((-6, 255), (-5, 3), (-4, b), (-3, c))
         for i in range(8) if mask >> i & 1}
    I = {(i, i, 0) for i in range(8)}
    B2 = matrix_product(B, B)
    rho = {(i, j, a+3) for i, j, a in matrix_product(B2, B2)} ^ I
    R = B
    tr = {}
    for n in range(1, 7):
        R = matrix_product(R, rho)
        tr[n] = len(R & I) % 2
    assert [tr[n] for n in range(3, 7)] == [b ^ c, b, 1, 0]
    return tr


# Polynomials in rho modulo rho^8, with bits in increasing powers.
def product8(x, y):
    out = 0
    for k in range(8):
        if (y >> k) & 1:
            out ^= x << k
    return out & 255


def digits(unit):
    d = []
    for k in range(1, 7):
        if (unit >> k) & 1:
            d.append(k)
            for p in (1, 2, 4):
                unit = product8(unit, 1 ^ (1 << (k*p)))
    assert unit & 127 == 1
    return d


def units(b, c):
    signs = field_signs(b, c)
    solutions = [x for x in range(0, 256, 4)
                 if product8(x, 1 ^ (2*b) ^ (c*x)) == 4]
    x, = solutions
    V = digits(1 ^ (2*b) ^ (c*x))
    U = digits(1 ^ (x >> 1))
    for I in range(b, 8, 2):  # exponents modulo eight
        def inverse_action(d):
            return sum(k*I if k in (1, 2, 4) else 4*signs[k] for k in d) % 8
        assert inverse_action(V) == ((b+2*c)*I) % 8
        assert inverse_action(U) == ((1-2*b)*I + 4*b*c) % 8
    print(f"b={b}, c={c}: V {V}, U {U}")


if __name__ == "__main__":
    masks()
    for b, c in product(range(2), repeat=2):
        check_polynomial(b, c)
        units(b, c)
    print("Passed: 4 determinants, mask rotation and sums, 16 unit-character pairs.")
