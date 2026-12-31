"""Exact arithmetic of J_Y(A) for the eleven local tests.

An integer A is the binary coefficient mask for A(T), with constant one.
Return phases as exponents of zeta_16. All traces are ring traces (or
their reductions), with the indicated binary polynomial lifted literally.
No octic pairing, putative comparison sign, or numerical complex sum enters.

For each irreducible factor f=prod(1+d_i T), of degree m, the centered
probe is the unramified induction of the weak character of d=d_1 with
prime value (-1)^(m-1). In the line tests the break is 2, so centering
and unramified induction signs are both trivial. In the cubic tests the
unramified induction over R contributes (-1)^((m-1)*br), canceled by
the prime value of the centered probe. Thus only Tate ratios for weak
twists in the unramified composita remain.
"""

from functools import lru_cache



def _require(test):
    if not test:
        raise ValueError("inconsistent local factor data")


def _divrem(x, y):
    q = 0
    while x.bit_length() >= y.bit_length():
        k = x.bit_length() - y.bit_length()
        q ^= 1 << k
        x ^= y << k
    return q, x


def _irred(n):
    return (n%2 and n>1 and all(_divrem(n,f)[1] for f in range(3,n,2)))

_IRRED = tuple(i for i in range(3,256,2) if _irred(i))


def _factors(A):
    _require(0 < A < 256 and A % 2 == 1)
    for f in _IRRED:
        while True:
            q, r = _divrem(A, f)
            if r:
                break
            yield f
            A = q
    _require(A == 1)


class _Ring:
    """The unramified ring modulo four, in its polynomial basis."""

    def __init__(self, p):
        _require(p in _IRRED)
        self.n = p.bit_length() - 1
        self.q = 1 << self.n
        self.p = self.lift(p)
        self.one = self.lift(1)
        self.s = self.lift(2) if self.n > 1 else (3,)

    def lift(self, x):
        return tuple((x >> j) & 1 for j in range(self.n))

    def mul(self, x, y):
        n = self.n
        z = [0] * (2*n-1)
        for i, a in enumerate(x):
            for j, b in enumerate(y):
                z[i+j] += a*b
        for j in range(2*n-2, n-1, -1):
            for i, a in enumerate(self.p):
                z[j-n+i] -= z[j]*a
        return tuple(a % 4 for a in z[:n])

    def power(self, x, k):
        y = self.one
        for _ in range(k):
            y = self.mul(y, x)
        return y

    def matrix(self, x):
        return tuple(self.mul(x, self.lift(1 << j)) for j in range(self.n))

    def trace(self, x):
        return sum(col[j] for j, col in enumerate(self.matrix(x))) % 4

    def mask(self, x):
        return sum((a & 1) << i for i, a in enumerate(x))


@lru_cache(None)
def _line_data(p):
    k = _Ring(p)
    # S is the root itself. The principal digit of S is obtained from
    # S^(q-1), which removes its Teichmuller part. This also handles S=-1.
    x = k.power(k.s, k.q-1)
    _require(k.mask(x) == 1)
    principal = tuple((a-b)//2 for a, b in zip(x, k.one))
    inv = k.power(k.s, 2*(k.q-1)-1)
    _require(k.mul(k.s, inv) == k.one)
    return k.trace(principal) % 2, k.trace(inv)


def _line(A, label):
    # For eta(1+2u)=i^Tr(S(u-u^2)), the law u -> u-u^2 is additive
    # modulo 4 for u+v+2uv, so the same formula holds after norm pullback.
    # Stationarity leaves x=S(1+2u) in the conductor-three Tate sum.
    # The remaining weight is i^Tr(S*u^2). A weak twist d adds xi_d(S)
    # and (-1)^Tr(d*u). Translate by d/S to get i^(-Tr(d^2/S)).
    # Sum over the Frobenius orbits in the tensor product of the two
    # residue fields. For all roots together sum d_i=A1 modulo 2,
    # sum lift(d_i)^2=A1-2*A2 modulo 4 by the elementary symmetric identity.
    # Repeated factors are counted and the squares do not depend on lifts.
    a1, a2 = (A >> 1) & 1, (A >> 2) & 1
    principal, inverse = _line_data(label)
    return (8*a1*principal - 4*(a1-2*a2)*inverse) % 16


# Arithmetic in R/(pi^6) = (Z/4)[pi]/(pi^3-2).
_ONE = (1, 0, 0)


def _mul(x, y):
    a, b, c = x
    d, e, f = y
    return ((a*d+2*(b*f+c*e)) % 4, (a*e+b*d+2*c*f) % 4,
            (a*f+b*e+c*d) % 4)


def _unit_table():
    # d=1+pi^6 is already trivial in both tests.
    result = {}
    x = _ONE
    for i in range(8):
        for j in range(2):
            for h in range(2):
                u = _mul(x, (1+2*j, 0, 2*h))
                result[u] = (i, j, h)
        x = _mul(x, (1, 1, 0))
    _require(x == _ONE and len(result) == 32)
    return result


_UNITS = _unit_table()


def _norm(k, z1, z2):
    # Norm to R by the determinant of multiplication by 1+pi*z1+pi^2*z2.
    m1, m2 = k.matrix(z1), k.matrix(z2)
    rows={0:_ONE}
    for j in range(k.n):
        nxt={}
        for mask,prev in rows.items():
            for i in range(k.n):
                if mask>>i&1:continue
                t=_mul(prev,(int(i==j),m1[j][i],m2[j][i]))
                sign = (-1)**((mask>>i).bit_count())
                key=mask|(1<<i)
                nxt[key]=tuple((a+sign*b)%4 for a,b in zip(nxt.get(key,(0,0,0)),t))
        rows=nxt
    return rows[(1<<k.n)-1]


def _sum(exponents):
    # Integral basis of Z[zeta_16], using zeta_16^8 = -1.
    v = [0]*8
    for i in exponents:
        v[i % 8] += 1 if i % 16 < 8 else -1
    return tuple(v)


def _cubic_sum(k, br, label, d):
    # Write x=1+pi*z1+pi^2*z2 modulo pi^3. Orthogonality on 1+2w
    # forces residue 1 since the last digit is nontrivial. On this group
    # the norm to R is 1+2 Tr(w) modulo pi^6. The values on 1+pi^3,
    # 1+pi^4, 1+pi^5 have sign exponents 0,label+[br=5],[br=5]
    # because a^4=1+pi^4+pi^5 mod pi^6. The weak twist adds d on
    # the first of these grades. Pairing with psi_R(x*2w/pi^br)
    # leaves exactly the following residue representatives.
    if br == 4:
        reps = ((d, i) for i in range(k.q))
    else:
        reps = [((label+1) % 2, d)]
    result = []
    for u, v in reps:
        x, y = k.lift(u), k.lift(v)
        i, _, h = _UNITS[_norm(k, x, y)]
        # N to the unramified field is 1+2*(x^3+x*y) modulo 4.
        digit = k.mask(k.power(x, 3)) ^ k.mask(k.mul(x, y))
        weak = k.trace(k.mul(k.lift(d), k.lift(digit))) % 2
        # psi_R(x/pi^br) uses 3*Tr(z_{br-3})/4 in Q/Z.
        additive = 12*k.trace(x if br == 4 else y)
        result.append(additive - 2*label*i - 8*h*(br == 5) + 8*weak)
    return _sum(result)


@lru_cache(None)
def _cubic_factor(f, br, label):
    k = _Ring(f)
    # Here f(T)=prod(1+d_i*T), so the weak digit is the inverse root.
    d = k.mask(k.power(k.s, k.q-2))
    plain = _cubic_sum(k, br, label, 0)
    twisted = _cubic_sum(k, br, label, d)
    _require(any(plain))
    matches = []
    for shift in range(16):
        v = [0]*8
        for j, a in enumerate(plain):
            v[(j+shift) % 8] = (-1)**((j+shift)//8)*a
        if tuple(v) == twisted:
            matches.append(shift)
    _require(len(matches) == 1)
    return matches[0]


def expected(A, kind, degree, br, label):
    """Return the exponent of J_Y(A) in Z/16 for a row of local_cases.csv."""
    A, degree, br, label = map(int, (A, degree, br, label))
    _require(0 < A < 256 and A % 2 == 1)
    if kind == "line":
        _require(br == 2 and label.bit_length() == degree+1)
        return _line(A, label)
    _require(kind == "cubic" and degree == 3 and
             (br, label) in ((4, 1), (4, 3), (5, 0), (5, 1)))
    return sum(_cubic_factor(f, br, label) for f in _factors(A)) % 16


if __name__ == "__main__":
    tests = [("line", p.bit_length()-1, 2, p) for p in _IRRED if p < 32]
    tests += [("cubic", 3, b, l) for b, l in ((4, 1), (4, 3), (5, 0), (5, 1))]
    for test in tests:
        values = [expected(A, *test) for A in range(1, 32, 2)]
        _require(values[0] == 0)
        print(*test, *values)

