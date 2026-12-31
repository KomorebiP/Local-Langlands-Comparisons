"""Characteristic-two residue checks for S4-wild, sections 3 and 4.

Run with Python 3.12. Coefficients use bit coordinates in the polynomial
basis. The precision cap is in powers of the finest local prime.
"""
import json
from itertools import product

if not __debug__:
    raise RuntimeError("This check requires Python assertions")

cap = 80
one = [1]
P = [0, 1]


def field(poly):
    global q, mul, inv, tr
    q = 1 << (poly.bit_length() - 1)

    def m(x, y):
        z = 0
        while x:
            if x & 1:
                z ^= y
            x >>= 1
            y <<= 1
            if y & q:
                y ^= poly
        return z

    mul = [[m(x, y) for y in range(q)] for x in range(q)]
    inv = [0] + [mul[x].index(1) for x in range(1, q)]
    tr = []
    for x in range(q):
        y, z = x, 0
        for _ in range(poly.bit_length() - 1):
            z ^= y
            y = m(y, y)
        assert z < 2
        tr.append(z)


def add(*args, n=cap):
    z = [0]*min(n, max((len(a) for a in args), default=0))
    for a in args:
        for i in range(min(len(a), len(z))):
            z[i] ^= a[i]
    return z


def times(*args, n=cap):
    z = one
    for a in args:
        b = [0]*min(n, len(z)+len(a)-1)
        for i, x in enumerate(z):
            if x:
                row = mul[x]
                for j in range(min(len(a), len(b)-i)):
                    b[i+j] ^= row[a[j]]
        z = b
    return z


def power(a, j, n=cap):
    if j < 0:
        return power(inverse(a, n), -j, n)
    z = one
    while j:
        if j & 1:
            z = times(z, a, n=n)
        j >>= 1
        if j:
            a = times(a, a, n=n)
    return z


def inverse(a, n=cap):
    z = [inv[a[0]]]
    assert z[0]
    # If a*z = 1 mod P^m, then a*(a*z^2) = 1 mod P^(2m).
    while len(z) < n:
        size = min(n, 2*len(z))
        z = expand(times(a, z, z, n=size), size)
    return z


def diff(a):
    return [x if i % 2 else 0 for i, x in enumerate(a)][1:]


def shift(a, j):
    return ([0]*j+a)[:cap]


def expand(x, n):
    return (x+[0]*n)[:n]


def norm_to(v, e, n):
    # Write each column of multiplication by u in the basis pi^j v^i.
    # The leading degrees j+ei are all different.
    rows = [expand(shift(power(v, i, e*n), j), e*n)
            for i in range(n) for j in range(e)]

    def norm(u):
        minors = {0: one}
        for col in range(e):
            a = expand(shift(u, col), e*n)
            c = [[0]*n for _ in range(e)]
            for i, row in enumerate(rows):
                if a[i]:
                    x = mul[a[i]][inv[row[i]]]
                    c[i % e][i // e] = x
                    a = add(a, times([x], row, n=e*n))
            assert not any(a)
            nxt = {}
            for sub, val in minors.items():
                for j, ent in enumerate(c):
                    if sub & (1 << j) or not any(ent):
                        continue
                    index = sub | (1 << j)
                    nxt[index] = add(nxt.get(index, []), times(val, ent, n=n))
            minors = nxt
        return expand(minors[(1 << e)-1], n)
    return norm


def absolute_norm(a):
    z = one
    for _ in range(q.bit_length()-1):
        z = times(z, a, n=len(a))
        a = [mul[x][x] for x in a]
    assert all(x < 2 for x in z)
    return z


def cubic_norm(a, d, n):
    # Norm v to v^3 by the three-by-three multiplication determinant.
    x = [a[i::3] for i in range(3)]
    z = add(*(shift(power(b, 3, n), i) for i, b in enumerate(x)),
            shift(times(*x, n=n), 1))
    return [mul[x][power([d], -i)[0]] for i, x in enumerate(expand(z, n))]


def quadratic(d):
    field(7)
    c = 2
    v = power(P, 2)
    for _ in range(14):
        v = times([inv[d]], add(power(P, 2), shift(power(v, 3), 1),
                                times([mul[d][d]], power(v, 4)),
                                power(v, 5), power(v, 7)))
    w = times(power(v, 4), inverse(add(one, power(v, 2), power(v, 3), shift(v, 1))))
    H = times(power(w[8:], -3), [d], power(v[2:], 2), diff(v)[6:],
              inverse(add(one, times([d], power(v, 3)))))
    n = 14 if d != 1 else 11
    m = (n+1)//2
    H = H[:n]
    assert H == ([3,0,0,1,2,0,1,0,0,0,2,0,1,0] if d == 3
                 else [1,0,0,1,1,0,0,0,0,0,0])
    nw, nv = norm_to(w, 8, 3), norm_to(v, 2, 10)

    def nu(a):
        return cubic_norm(nv(a), d, 4)

    def log_lambda(a, r):
        # exponent of i in lambda_{i^r} on binary units
        assert a[0] == 1
        x, y, z = a[1:]
        return (r*(x+2*y)+2*(z ^ (x*y))) % 4

    def rho_digit(a):
        b = nw(a)
        assert b[1] == 0
        return tr[mul[b[2]][inv[b[0]]]]

    ans = []
    for r in ([None,0,1,2,3] if d == 3 else range(4)):
        digits = []
        for j in range(n-1, m-1, -1):
            signs = []
            for x in [1,2]:
                a = add(one, shift([x], j))
                k = 0 if r is None else log_lambda(absolute_norm(nu(a)), r)
                assert not k%2
                signs.append(rho_digit(a) ^ (k//2))
            digits.append(next(z for z in range(4)
                               if [tr[z],tr[mul[c][z]]]==signs))
        U = times(digits, inverse(H), n=n-m)
        if d==3:
            assert U == ([1]+[0]*6 if r is None
                         else [3,0,0,3,3,0,3 if r%2==0 else 2])
            assert not tr[times(U,H)[n-1]] and not rho_digit(U)
            if r is not None:
                assert absolute_norm(nu(U)) == [1,1,1-r%2,0]
                # Exterior lambda(w^3)=i^(2r), by N(w^3)=(t/a)^3.
                phase = (2*r - log_lambda(absolute_norm(nu(U)), r))%4
                assert phase == (2+3*r)%4
        else:
            assert U == ([1,0,0,0,1] if r%2==0 else [1,0,0,1,0])
            for x in range(4):
                u = U+[x]
                assert not tr[times(u,H)[n-1]]
                b = nw(u)
                assert b[:2] == [1,x]
                assert b[2] == ([0,0,1,1] if r%2==0 else [1,0,3,2])[x]
                assert nu(u) == ([1,0,0,x] if r%2==0 else [1,1,0,0])
                # Quotient against the r=2 reference. The common linear
                # digit in the w-norm removes the unspecified rho value.
                rho_ratio = tr[b[2] ^ [0,0,1,1][x]]
                change = (2*rho_ratio+log_lambda(absolute_norm(nu(u)), r)
                          -2*tr[x])%4
                assert change == 2*(r%2)
            # N(pi^3) and N(w^3) have equal initial unit modulo u^2.
            a = norm_to(v, 2, 13)(power(P, 3))
            assert cubic_norm(a, 1, 5)[:5] == [0,0,0,1,1]
        ans.append({'r':r, 'H_times_U':digits, 'unit':U})
    return ans


def quartic():
    field(11)
    A = 2
    a = lambda n: power([A], n)[0]
    for delta in range(8):
        v = shift([A],4)
        for _ in range(10):
            v = add(shift(power(v,4),3),
                    shift(add([A], times([A ^ a(2)], power(v,3)),
                              times([delta],power(v,5)), times([A],power(v,6))),4))
        w = v[4:]
        h = times(power(w,2), diff(v)[18:], inverse(add(one,power(v,3))))
        assert h[:16] == [a(6)]+[0]*11+[a(3),0,0,0]
        y = add(shift(inverse(w),3),times([a(2)],power(w,-2)))
        def reduce(b,l):
            f = add(shift(times([b],power(y,3)),12),
                    shift(times([l],y),28),power(w,-9))
            out = {}
            for pole in range(6,37):
                z, i = f[36-pole], pole
                while i%2 == 0:
                    i //= 2
                    z = power([z],4)[0]
                if i >= 6:
                    out[i] = out.get(i,0)^z
            return {k:v for k,v in out.items() if v}
        assert [b for b in range(1,8) if 21 not in reduce(b,0)] == [a(2)]
        for l in range(8):
            assert reduce(a(2),l) == {15:a(6),9:A}
        nv = norm_to(v,4,7)
        for j, x in product(range(5,10),range(8)):
            if j not in [6,8,9]:
                continue
            z = absolute_norm(cubic_norm(nv(add(one,shift([x],j))),1,3))
            assert z[:2] == [1,0]
            assert z[2] == tr[mul[{6:a(2),8:0,9:a(4)}[j]][x]]
        p = cubic_norm(nv(P),1,3)
        assert absolute_norm(p[1:]) == [1,1]
        for parity in range(2):
            rhs = add([a(6)],shift([A ^ (parity*a(4))],6))
            u = times(rhs,inverse(h),n=8)
            assert u == [1]+[0]*5+[a(2+parity),0]
            assert not tr[times(h,u)[15]]
            if parity:
                assert tr[mul[a(2)][u[6]]] == 1
    return {'delta':8,'linear_coefficients':8,'norm_digits':8*3*8,'survivors':16}


if __name__ == '__main__':
    print(json.dumps({'c':quadratic(3),'one':quadratic(1),
                      'quartic':quartic()},indent=2))
