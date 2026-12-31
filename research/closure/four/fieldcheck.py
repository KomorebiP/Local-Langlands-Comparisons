"""Independent norm and phase check for FieldFour.md. Python 3.12, no imports from the project."""
from functools import reduce
from itertools import product
from operator import xor

if not __debug__:
    raise RuntimeError("enable assertions")


def check(polynomial):
    q = 1 << (polynomial.bit_length() - 1)
    k = range(q)

    def multiply(a, b):
        z = 0
        while b:
            if b & 1:
                z ^= a
            b >>= 1
            a <<= 1
            if a >= q:
                a ^= polynomial
        return z

    table = [[multiply(a, b) for b in k] for a in k]

    def power(x, n):
        z = 1
        for _ in range(n % (q - 1)):
            z = table[x][z]
        return z if x else 0

    def tr(x):
        return reduce(xor, (power(x, j) for j in (1, 2, 4) if j < q))

    # Coefficients are low to high. Operations depend only on digits below N.
    N = 56
    def add(*args):
        z = [0] * N
        for a in args:
            for i, x in enumerate(a[:N]):
                z[i] ^= x
        return z

    def times(*args):
        z = [1]
        for a in args:
            w = [0] * N
            for i, x in enumerate(z):
                if x:
                    for j, y in enumerate(a[:N-i]):
                        w[i+j] ^= table[x][y]
            z = w
        return z

    def inv(a):
        a = add(a)
        assert a[0]
        z = [power(a[0], -1)]
        for i in range(1, N):
            z.append(table[z[0]][reduce(xor, (table[a[i-j]][t] for j,t in enumerate(z)))])
        return z

    def exp(a, n):
        if n < 0:
            return exp(inv(a), -n)
        return times(*([a] * n))

    def shift(a, i):
        return ([0]*i + a)[:N]

    def diff(a):
        return [v if i%2 else 0 for i,v in enumerate(a)][1:]

    # Norm directly to k((p)), including the cubic stage when p=x.
    # First determine the Eisenstein polynomial of pi modulo p^m.
    def norm(p, e, m):
        nonlocal N
        old = N
        N = e*m
        assert p[e] and not any(p[:e])
        rem = shift([1],e)
        F = [[0]*m for _ in range(e)]
        for i in range(1, m):
            pi = exp(p, i)
            for j in range(e):
                F[j][i] = table[rem[e*i+j]][power(pi[i*e], -1)]
                rem = add(rem, times([F[j][i]], shift(pi,j)))
        assert not any(rem)
        N = old

        # Eliminate multiplication by U on k[[p]][T]/(F), F monic of degree e,
        # by Gaussian pivots, without expansion on subsets.
        def unit(u):
            nonlocal N
            assert u[0]
            N = m
            col = [[0]*m for _ in range(e)]

            def step(col):
                v = [[0]]+col[:-1]
                return [add(y,times(f,col[-1])) for y,f in zip(v,F)]

            for x in reversed(u):
                col = step(col)
                col[0][0] ^= x
            matrix = []
            for _ in range(e):
                matrix.append(col)
                col = step(col)
            det = [1]
            for i in range(e):
                pivot = matrix[i][i]
                # The reduction is triangular with unit diagonal entries.
                assert pivot[0]
                det = times(det,pivot)
                for j in range(i+1,e):
                    if any(matrix[j][i]):
                        t = times(matrix[j][i],inv(pivot))
                        for h in range(i+1,e):
                            matrix[j][h] = add(matrix[j][h],times(matrix[i][h],t))
            N = old
            return det

        return unit,F[0]

    def absolute(a):
        nonlocal N
        old,N = N,len(a)
        p = times(*[[power(x,j) for x in a] for j in (1,2,4) if j < q])
        assert all(x < 2 for x in p)
        N = old
        return p

    def pair(v, d):
        # Solve for R=(1+d*v^3)^(1/3) by Newton on the *unit* equation.
        u = add([1], times([d],exp(v,3)))
        r = [1]
        for _ in range(5):
            r = times(u,exp(r,-2))
        assert exp(r,3)==u
        return r

    def lift(d, delta):
        # Use the unexpanded, pole-cancelled field equation.
        v = [0]*N
        gap = 2 if q == 4 else 4
        for _ in range(16):
            # (R+1)/v^3 = d/(1+R+R^2)
            r = pair(v,d)
            div = times([d],inv(add([1],r,exp(r,2))))
            if q == 4:
                w = times([power(d,-1)],add(shift([1],2),shift(exp(v,3),1),
                         exp(v,5),times(v,add(div,[d]))))
            else:
                w = add(shift(exp(v,4),3),shift(add(times([2],div),
                        times([4],exp(v,3)),times([delta],exp(v,5))),4))
            if v == w:
                assert not any(v[:gap]) and v[gap]
                return v
            v = w
        raise RuntimeError("did not reach fixed point")

    if q == 4:
        for d in (1,3):
            v = lift(d,0)
            x = times([d],exp(v,3))
            w = times(exp(v,4),inv(add([1],exp(v,2),exp(v,3),shift(v,1))))
            nw,_ = norm(w,8,3)
            nx,prime = norm(x,6,4)
            # N(pi) mod x^4 suffices to test the normalized N(pi^3).
            if d==1:
                assert exp(prime[1:],3)[:2] == [1,1]
            H = times(exp(w[8:],-3),diff(x)[10:],inv(add([1],x)))
            n = 11 if d == 1 else 14
            m = (n+1)//2
            assert H[0]
            def char(u,r):
                b = nw(u)
                a = table[b[1]][power(b[0],-1)]
                y = table[b[2]][power(b[0],-1)] ^ (2 if a==3 else 0)
                # rho(1+w) = i^l, rho(1+c*w)= i^h; all four choices.
                i,j = a&1,a>>1
                t = 0
                if r is not None:
                    _,a,b,c = absolute(nx(u))
                    t = r*(a+2*b)+2*(c^(a*b))
                return i,j,2*tr(y)+t
            totals = {}
            for r in ([None] if d==3 else [])+list(range(4)):
                digits = []
                for j in range(n-1,m-1,-1):
                    vals = []
                    for z in k:
                        i,h,t = char(add([1],shift([z],j)),r)
                        assert not (i or h or t%2)
                        vals.append(t//2%2)
                    digits.append(next(y for y in k if [tr(table[y][z]) for z in k]==vals))
                lead = times(digits,inv(H))[:n-m]
                assert lead[0]
                if d==1:
                    assert lead == ([1,0,0,1,0] if r%2 else [1,0,0,0,1])
                elif r is None:
                    assert lead == [1,0,0,0,0,0,0]
                else:
                    assert lead == [3,0,0,3,3,0,3 if r%2==0 else 2]
                sums = {}
                for l,h in product((0,2),(1,3)):
                    s = 0
                    for z in product(k,repeat=2*m-n):
                        U = lead+list(z)
                        assert not tr(times(U,H)[n-1])
                        if d==1:
                            j0 = z[0]
                            b0 = ([1,0,3,2] if r%2 else [0,0,1,1])[j0]
                            assert nw(U)==[1,j0,b0]
                            assert nx(U)==([1,1,0,0] if r%2 else [1,0,0,j0])
                        elif r is not None:
                            assert nw(U)==[2,0,2*(r%2)]
                            assert absolute(nx(U))==[1,1,1-r%2,0]
                        i,j,t = char(U,r)
                        exponent = 2*tr(times(U,H)[n-1])-i*l-j*h-t
                        if r is not None and d==3:
                            exponent += 2*r
                        s += (1,1j,-1,-1j)[exponent%4]  # Gaussian units, exact
                    assert s.real**2+s.imag**2 == q**(2*m-n)
                    sums[l,h] = s
                totals[r] = sums
            for r in range(4):
                for key,val in totals[r].items():
                    if d==3:
                        assert val == -(1,1j,-1,-1j)[(3*r)%4]*totals[None][key]
                    else:
                        assert val == (-1)**r*totals[2][key]
        return

    # Quartic over F8. The additive character is the trace residue of ds/s.
    for delta in k:
        v = lift(1,delta)
        x = exp(v,3)
        nx,prime = norm(x,12,3)
        assert absolute(prime[1:]) == [1,1]
        H = times(diff(x)[26:],inv(add([1],x)))
        assert H[0]
        y = add(shift(inv(v[4:]),3),times([4],exp(v[4:],-2)))  # pi^8 y

        def poles(b,c):
            f = add(shift(times([b],exp(y,3)),12),shift(times([c],y),28),
                    exp(v[4:],-9))
            out = {}
            for i in range(36):
                j,t = 36-i,f[i]
                while j%2==0:
                    j,t = j//2,power(t,4)
                out[j] = out.get(j,0)^t
            return {j:t for j,t in out.items() if j>=6 and t}
        for c in k:
            for b in range(1,8):
                a = poles(b,c)
                if b == 4:
                    assert a == {15:power(2,6),9:2}
                else:
                    assert a.get(21)
        def bit(u):
            z = absolute(nx(u))
            assert z[:2] == [1,0]
            return z[2]
        cuts = {}
        for j in (6,*range(8,16)):
            values = [bit(add([1],shift([z],j))) for z in k]
            cuts[j] = next(y for y in k if [tr(table[y][z]) for z in k]==values)
        assert cuts == {6:4,8:0,9:power(2,4),**dict.fromkeys(range(10,16),0)}
        for parity in (0,1):
            high = poles(4,0)
            rhs = [high.get(j,0)^(parity*cuts[j]) for j in range(15,7,-1)]
            u = times(rhs,inv(H))[:8]
            assert u == [1,0,0,0,0,0,power(2,2+parity),0]
            assert tr(times(u,H)[15]) == 0
            if parity:
                assert bit(u) == 1  # cancels the exterior sign from pi^42

if __name__ == '__main__':
    check(7)
    check(11)
    print('Direct norms to x and w verified. All four rho choices, 8 quartic shifts and 448 pole reductions passed.')

