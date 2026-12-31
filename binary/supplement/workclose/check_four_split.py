"""Binary Swan-four split signs. Run with Python 3.10+ and no extra packages."""
from collections import Counter
from itertools import combinations, product


def check(test):
    if not test:
        raise ValueError("failed identity")


# A Laurent chain matrix over Z. Each source column lists the absolute integer
# target (including the t-power through e_(i+8)=t e_i) and its coefficient.
def elementary(shift, sources=range(8)):
    return tuple({i + shift: 1} if i in sources else {} for i in range(8))


def clean(x):
    return {j: n for j, n in x.items() if n}


def add(*a):
    z = [Counter() for _ in range(8)]
    for mat in a:
        for row, elem in zip(z, mat):
            row.update(elem)
    return tuple(map(clean, z))


def neg(a):
    return tuple({j: -n for j, n in row.items()} for row in a)


def mul(a, b):
    z = [Counter() for _ in range(8)]
    for i, col in enumerate(b):
        for j, x in col.items():
            m, r = divmod(j, 8)
            for k, y in a[r].items():
                z[i][k + 8*m] += x*y
    return tuple(map(clean, z))


def power(a, n):
    out = I
    for _ in range(n):
        out = mul(out, a)
    return out


def verify_minimal(a, terms):
    # coefficients indexed by (X power, t power). Full degree follows
    # separately from an initial shift prime to 8.
    total = add()
    for (r, s), c in terms.items():
        m = mul(elementary(8*s), power(a, r))
        for _ in range(abs(c)):
            total = add(total, m if c > 0 else neg(m))
    check(total == add())


def normalized_inverse(a, shift):
    # Return a^(-1) up to relative shifts >=5 over F2. The checked
    # leading coefficient is exactly one mod 2 on every column.
    b = elementary(-shift)
    x = add(mul(b, a), neg(I))
    check(all(j > i or c % 2 == 0 for i, col in enumerate(x) for j, c in col.items()))
    return mul(add(*(power(neg(x), n) for n in range(5))), b)


def digits(a, start=1, count=4):
    return tuple(sum((col.get(i + d, 0) % 2) << i for i, col in enumerate(a))
                 for d in range(start, start+count))


def phase(b, x):
    return digits(mul(b, x), 0, 1)[0].bit_count() % 2


def unit(b, a, want):
    check(digits(a, 0, 2) == (255, 0))
    check(digits(a, 2, 1)[0] % 17 == 0)
    check(phase(b, add(a, neg(I))) == want)


I = elementary(0)
t = elementary(8)
g = elementary(-4)
quartic = add(g, elementary(-2, range(4)))
s = add(mul(t, power(quartic, 2)), neg(I))
for x in (s, add(mul(quartic, power(s, 2)), neg(I))):
    # Restrict the repeated quartic action to either parity summand.
    check(digits(x, 1, 2) == (0, 255))
    mask = digits(mul(quartic, x), 0, 1)[0]
    for alternate in (85, 170):
        check((mask & alternate).bit_count() % 2 == 1)
repeated = {(8, 0): 1, (6, -1): -4, (4, -2): 6, (2, -3): -4, (0, -4): 1}
for a in range(2):
    b = add(g, elementary(-3, range(4)), elementary(-2, range(a)))
    verify_minimal(b, repeated | {(1 + 2*a, -3 + a): -1})
    r = add(mul(t, power(b, 2)), neg(I))
    w = mul(b, power(r, 4))
    check(digits(r)[0] == 255)
    unit(b, add(I, power(r, 2)), a)
    unit(b, add(I, power(r, 3)), 1)
    unit(b, add(I, power(r, 4)), 0)
    if a:
        unit(b, w, 1)
    else:
        check(digits(w, 0, 5) == digits(add(I, r), 0, 5))
    unit(b, add(I, neg(mul(mul(t, b), normalized_inverse(power(r, 2), 2)))), 0)
    print("A", a, "rho", digits(r), "beta*rho^4", digits(w))

b = add(g, elementary(-1, range(4)))
verify_minimal(b, repeated | {(3, -1): -1})
r = add(mul(t, power(b, 2)), neg(I))
unit(b, mul(power(b, 3), power(r, 4)), 0)
unit(b, add(I, neg(mul(power(r, 2), normalized_inverse(mul(t, b), 4)))), 0)
print("B rho", digits(r))

b = add(g, elementary(-2, range(4)), elementary(-1, range(2)))
v = dict(repeated)
v.update({(5, -1): -2, (3, -2): 4, (1, -3): -2, (4, -1): -1, (2, -2): 2})
verify_minimal(b, v)
r = add(mul(t, power(b, 2)), neg(I))
tau = add(power(r, 2), neg(mul(t, b)))
tau_i = normalized_inverse(tau, 5)
shears = [elementary(1, [j, j+4]) for j in range(4)]
Q = Qi = I
for j, x in enumerate(shears):
    y = shears[(j+1) % 4]
    diff = add(mul(mul(tau, x), tau_i), neg(y))
    check(digits(diff)[0] == 0 and digits(diff)[1] % 17 == 0)
    check(phase(b, mul(diff, y)) == 0)
    print("C conjugation", j, digits(diff, 2, 2))
    Q, Qi = mul(Q, add(I, x)), mul(add(I, neg(x)), Qi)
w = mul(power(b, 5), power(tau, 4))
h = mul(mul(t, r), power(tau_i, 2))
unit(b, mul(w, Qi), 0)
unit(b, h, 0)
print("C tau", digits(tau, 5, 3), "g", digits(w), "g/Q", digits(mul(w, Qi)), "h", digits(h))


# Direct sum of reverse phases on the three leading rectangular spaces.
# A vector is (quadratic block, basis index in block). All t symbols become
# one in gr F after the degrees of homogeneous entries have been fixed.
def reverse(label, y, n):
    X = list(product(range(4), range(2)))
    Y = list(product(range(n), range(2)))

    def grade(x):
        i, j = x
        return (-i*(4+y)-4*j) % 8

    def L(x):
        i, j = x
        if i < n:
            return x
        if label == "B":
            return (i-2, 1-j)  # R^2 = t^-1 alpha
        return None

    def trace(matrix, mixed):
        count = 0
        for i, j in matrix:
            if mixed and not (i[0] < j[0]):
                continue
            k = (i[0], 1-i[1])  # gamma times the leftmost map
            if (j, k) in matrix:
                count += 1
        return count

    basis = [(x, y0) for x in X for y0 in Y if (grade(x)-grade(y0)) % 8 == 2]
    print(label, "v basis", basis)

    def exponent(indices):
        indices = set(indices)
        rect = {basis[i] for i in indices}
        p = {(x, z) for x, y0 in rect for z in X if L(z) == y0}
        hits = Counter((L(x), y0) for x, y0 in rect if L(x) is not None)
        q = {pair for pair, c in hits.items() if c % 2}
        out = (trace(q, False) + trace(p, True) + trace(q, True)) % 2
        if label == "B":
            a, b, c, d = (sum(i in indices for i in (j, j+1)) for j in (0, 2, 4, 6))
            check(out == (a*(b+d) + c*d) % 2)
        else:
            check(out == 0)
        if label == "C":
            # At y=1/4 the new basis is (I, J; 0, I) in quartic
            # blocks. J interchanges the two digits per quadratic copy.
            def change(x):
                i, j = x
                return [x, (i-2, 1-j)] if i >= 2 else [x]

            corrected = Counter((z, k) for i, j in p for z in change(i)
                                for k in X if j in change(k))
            maps = {ij for ij, x in corrected.items() if x % 2}
            check(all(i[0] % 2 == 1 and j[0] % 2 == 0 for i,j in maps))
            check(trace(maps, True) == 0)
        return out

    m = len(basis)
    check(not any(exponent([i]) for i in range(m)))
    monomials = [ij for ij in combinations(range(m), 2) if exponent(ij)]
    counts = Counter(exponent(i for i in range(m) if (mask >> i) & 1)
                     for mask in range(2**m))
    print(label, "monomials", monomials, "counts", counts)
    check(counts[0] > counts[1])
    check((counts[0], counts[1]) == ((160, 96) if label == "B" else
                                    (2**m, 0)))


reverse("A", 3, 2)
reverse("AD", 3, 1)
reverse("B", 2, 2)
reverse("C", 2, 1)
