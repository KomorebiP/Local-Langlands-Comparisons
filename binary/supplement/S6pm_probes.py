"""Finite checks for S6p-lower-matrix §5 and S6p-lower-two §3.2.

Use F_4 = F_2[w]/(w^2+w+1), with w encoded by 2. All phases here
are exponents of i modulo 4, with the independent residue factor removed.
"""
from itertools import product

k = range(4)
units = range(1, 4)


def mul(*xs):
    z = 1
    for x in xs:
        z = ((x & 1) * z) ^ ((x >> 1) * (z << 1))
        if z & 4:
            z ^= 7
    return z


def tr(x):
    return x >> 1


def characters(a, c):
    # Choose each fourth-root lift on a binary basis and extend by the polar law.
    ac = mul(a, c)
    for r, s in product((0, 2), repeat=2):
        l1 = tr(ac) + r
        lw = tr(mul(ac, 2, 2)) + s
        ell = (0, l1, lw, (l1 + lw + 2 * tr(mul(ac, 2))) % 4)
        for x, y in product(k, repeat=2):
            assert ell[x ^ y] == (ell[x] + ell[y] + 2 * tr(mul(ac, x, y))) % 4
        yield ell


def probes(a, c, ell):
    def f(R, N):
        p3 = mul(R, R, R) ^ mul(R, N)
        z = mul(a, N ^ mul(R, R)) ^ mul(c, p3)
        return (2 * tr(z) - ell[mul(c, R)]) % 4

    answers = []
    for R in units:
        # R = R^-2 in the group of order three.
        norms = [N for N in units if tr(mul(R, N))]
        assert len(norms) == 2
        answers.append(f(R, 0))
        for N in norms:
            assert (f(R, N) - f(R, 0)) % 4 == 2 * tr(mul(a ^ mul(c, R), N))
            answers.append(f(R, N))
    return tuple((3 * z) % 4 for z in answers)


def matrix(a, c, ell):
    ac = mul(a, c)
    Q = (ell[c] + 2 * tr(ac)) % 4
    assert (2 * Q) % 4 == 2 * tr(a)
    J = -ell[a] % 4
    alpha = tr(mul(a, c, c))
    g = tr(mul(a ^ 1, c, c))
    h = 1 ^ alpha ^ int(a != 0) ^ tr(a)
    upper = (2 * tr(ac ^ a ^ c) - Q) % 4
    for v in (1, 3):
        q = (2 * h - v * g - ell[1]) % 4
        if c == 1:
            if a < 2:
                fixed = ell[2] == ell[3]
                assert ell[1] == 2 * (a ^ int(not fixed))
                expected = 2 * int(fixed)
            else:
                assert alpha == 1 and Q % 2
                expected = Q - v
        else:
            assert alpha == int(a in (1, mul(c, c)))
            assert (J == 0 if a == 0 else J % 2 == 1)
            if a in (0, c):
                expected = 2 - v - ell[1]
            elif a == 1:
                expected = 2 + J
            else:
                expected = 2 + J + Q
        assert q == expected % 4
        if v == 1:
            q_i = q
    return alpha, J, q_i, upper


def main():
    all_probes = set()
    for c in units:
        labels = set()
        for a in k:
            for ell in characters(a, c):
                all_probes.add(probes(a, c, ell))
                signs = matrix(a, c, ell)
                labels.add(signs)
                assert signs == matrix(mul(a, a), mul(c, c), (0, ell[1], ell[3], ell[2]))
        if c != 1:
            assert len(labels) == 16
    assert len(all_probes) == 48
    print("48 distinct cubed probe vectors. Both cubic signs and Frobenius checked.")
    print("16 distinct matrix vectors per nonbinary leading label, before residue choices.")


if __name__ == "__main__":
    main()
