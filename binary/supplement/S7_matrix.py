"""Finite checks for S7-matrix.md. Roots are powers of zeta_8."""
from collections import Counter, defaultdict
from itertools import product


def mul(x, y):
    """F_2[X]/X^8."""
    out = 0
    for i in range(8):
        if (y >> i) & 1:
            out ^= x << i
    return out & 255


def power(x, n):
    assert x & 1
    out = 1
    for _ in range(n % 8):
        out = mul(out, x)
    return out


def unit_values(generators):
    values = {1: 0}
    for j, exponent in enumerate(generators, 1):
        new = {mul(x, (1 << j) | 1): (v + exponent) % 8 for x, v in values.items()}
        assert not (new.keys() & values.keys())
        values.update(new)
    return values


def strict(a, b, c):
    """Use multiplication by x at t=2, reduced modulo four before dividing by t."""
    A = [[int(i == j+1) for j in range(8)] for i in range(8)]
    for i, bit in enumerate([1, a, b, c]):
        A[i][7] = 2*bit
    M = A
    traces = []
    for i in range(1, 9):
        t = sum(M[j][j] for j in range(8)) % 4
        if i == 1:
            assert t == 0
        if i >= 5:
            assert t % 2 == 0
            traces.append(t//2)
        M = [[sum(M[j][l]*A[l][k] for l in range(8)) % 4 for k in range(8)]
             for j in range(8)]
    assert traces == [c, 0, a, 0]
    return [4*t for t in traces]


# Terms below monic: (coefficient, power of t, power of Z).
tests = {
    'D3': (3, [(-1, 0, 1), (-1, -1, 0)]),
    'D4': (4, [(-1, 0, 1), (-1, -1, 0)]),
    'D': (2, [(-1, -1, 0)]),
    'B*': (4, [(-2, -1, 2), (1, -2, 0)]),
    'Bj': (4, [(1, -1, 2), (1, -2, 0)]),
    'P': (4, [(-2, -1, 2), (1, -2, 0), (-1, -1, 1)]),
    'L': (3, [(1, -2, 0)]),
    'R': (4, [(-1, -3, 0)]),
    'C': (4, [(-1, -3, 0), (-1, -2, 1)]),
}


def forward(key, A):
    # Substitute B=x/t and t=x^8/A into P_test(B)/B^m.
    m, terms = tests[key]
    out = 1
    for coeff, j, k in terms:
        shift = 8*j + 7*(m-k)
        assert shift >= 4
        if coeff % 2:
            out ^= mul(1 << shift, power(A, k-m-j))
    return out


def reverse(key, A, digit=0):
    # G=1+a y+b y^2+c y^3-y^8/t on the dual test, y=tD.
    if key in ('D3', 'D4'):
        return 0
    if key in ('D', 'B*', 'Bj', 'P'):
        m, terms = tests[key]
        assert all(k != m-1 for _, _, k in terms)
        c2 = sum(n*2**(i+1) for n, i, k in terms if k == m-2)
        return (4*((A >> 1) & 1)*(-2*c2)) % 8
    e = 3 if key == 'L' else 4
    q = int(key == 'C')
    G = A ^ ((1 + 2*q) << (8-e))
    unit = G & ((1 << e)-1)
    exponents = [digit, 2*digit] + ([0] if e == 4 else [])
    return {x & ((1 << e)-1): v for x, v in unit_values(exponents).items()}[unit]


def check():
    families = []
    lower = defaultdict(set)
    signatures = Counter()
    for a, b, c in product(range(2), repeat=3):
        A = 1 + 2*a + 4*b + 8*c
        last = strict(a, b, c)
        for u, v in product(range(c, 8, 2), range(2*a, 8, 4)):
            theta = unit_values([u, 2*u, v]+last)
            assert len(theta) == 128
            W8 = -theta[A] % 8
            assert W8 == (-(a+2*b)*u - (c ^ (a*b))*v) % 8
            def result(k, d=0):
                return (reverse(k, A, d) - theta[forward(k, A)]) % 8
            for key in ('D3', 'D4', 'B*', 'P'):
                assert result(key) == 0
            for key in ('D', 'Bj'):
                assert result(key) == 4*a
            for sign in (1, -1):
                assert result('L', -2*sign) == (4*b + 2*sign*a) % 8
                assert result('C', -2*sign) == (4*(a*b+b+c)-2*sign*a) % 8
            for i in (0, 1):
                assert result('R', 4*i) == 4*((a+a*b+c+i*a) % 2)
            families.append((a, b, c, u, v))
            key = result('L', -2), result('R', 0)
            lower[key].add((a, b, c))
            signatures[W8, key] += 1
    assert len(families) == 64 and len(lower) == 8
    assert all(len(v) == 1 for v in lower.values())
    sizes = Counter(signatures.values())
    assert sizes == {8: 1, 4: 6, 2: 16}
    assert sum(w == 0 for w, _ in signatures) == 5
    print(f"{len(families)} families; {len(lower)} lower tuples; "
          f"{len(signatures)} signatures with W^8; sizes {dict(sizes)}.")


if __name__ == '__main__':
    check()
