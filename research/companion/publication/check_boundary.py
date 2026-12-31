"""Exact finite checks for the break-two calculation. No packages required."""
from itertools import product


def mul(x, y):
    r = 0
    for _ in range(8):
        if y & 1:
            r ^= x
        y >>= 1
        x <<= 1
        if x & 256:
            x ^= 0x11D
    return r


def conjugates(x):
    for _ in range(8):
        yield x
        x = mul(x, x)


def field_coefficients(x):
    """Trace and second elementary sum, by residue conjugates."""
    a = b = 0
    for y in conjugates(x):
        b ^= mul(a, y)
        a ^= y
    assert a in (0, 1) and b in (0, 1)
    return a, b


def matrix_coefficients(cols):
    """Trace and coefficient of s^2 in det(I+sD), by principal minors."""
    t = e = 0
    for i, c in enumerate(cols):
        d = (c >> i) & 1
        e ^= t & d
        t ^= d
        for j in range(i):
            e ^= (c >> j) & (cols[j] >> i) & 1
    return t, e


def phase(coeff, sign):
    a, b = coeff
    return (1j ** (sign * a + 2*b))


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    powers = [1]
    for _ in range(255):
        powers.append(mul(powers[-1], 2))
    assert powers[-1] == 1 and len(set(powers[:-1])) == 255
    field = [field_coefficients(x) for x in range(256)]
    matrix = [matrix_coefficients([mul(x, 1 << i) for i in range(8)]) for x in range(256)]
    assert field == matrix
    for sign in (1, -1):
        # q on a single binary digit has two possible primitive fourth roots.
        q = [phase(c, sign) for c in field]
        total = sum(q)
        assert abs(total) == 16
        for d in range(256):
            shifted = 0
            for z in range(256):
                chi = (-1)**field[mul(d, z)][0]
                assert q[d ^ z] == q[d]*q[z]*chi
                shifted += chi*q[z]
            assert shifted*phase(matrix[d], sign) == total
        for n in (1, 2, 3, 4):
            # Exhaust the small matrix sums, without invoking the product rule.
            full = sum(phase(matrix_coefficients(cols), sign)
                       for cols in product(range(1 << n), repeat=n))
            assert full == (1 + 1j**sign)**n * 2**(n*(n-1)//2)
    print("PASS 256 multiplication matrices and residue conjugate calculations.")
    print("PASS 131072 polarizations and 512 shifted sums, both fourth-root choices.")
    print("PASS full matrix sums in sizes 1 to 4, both fourth-root choices.")
    print("All complex arithmetic here has integral real and imaginary parts of magnitude below 2^53.")


if __name__ == "__main__":
    main()
