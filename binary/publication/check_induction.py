"""Independent direct binary-matrix trace at the cyclic exchange of two grades."""
from itertools import product
from math import isqrt


def matrix_trace(f, degree):
    return sum((f(1 << i) >> i) & 1 for i in range(degree)) % 2


def verify(f, r):
    degree = f*r
    q = 1 << degree
    mod = {2: 7, 4: 19}[degree]
    L = range(q)

    def mul(x,y):
        u=0
        while y:
            if y & 1:
                u ^= x
            x <<= 1
            if x >= q:
                x ^= mod
            y >>= 1
        return u

    def power(x,n):
        p=1
        for _ in range(n):
            p=mul(p,x)
        return p

    # V is the direct sum of all Frobenius powers not fixing k.
    basis=[(1 << j,i) for i in range(degree) if i % f for j in range(degree)]
    n=len(basis)
    maps=[[mul(a,power(x,1<<i)) for x in L] for a,i in basis]
    digits=[d for d in L if power(d,1<<f)==d and power(d,1<<(f//2))!=d]
    reg=[z for z in L if power(z,1<<(degree//2))!=z]
    assert (n,len(digits),len(reg)) == {(2,1):(2,2,2),(2,2):(8,2,12),(4,1):(12,12,12)}[f,r]
    for d,a in product(digits,reg):
        inv=power(a,q-2)
        conjugates=[[mul(a,g[mul(inv,x)]) for x in L] for g in maps]
        # Direct trace of (d*u-u*d) o (a*v*a^-1), without a field-trace formula.
        rows=[]
        for u in maps:
            y=[mul(d,u[x]) ^ u[mul(d,x)] for x in L]
            rows.append(sum(matrix_trace(lambda x: y[v[x]],degree)<<j
                            for j,v in enumerate(conjugates)))
        masks=[0]
        for row in rows:
            masks += [x^row for x in masks]
        raw=sum(1-2*((x&b).bit_count()&1) for x,b in enumerate(masks))
        assert raw == (-1)**r * isqrt(len(masks))
        # A regular residue element fixes no point other than zero in this slot.
        assert all(power(a,1<<i)!=a for _,i in basis)
    print(f"PASS degree {f}, residue multiplicity {r}, {len(digits)*len(reg)} traces, "
          f"{(1<<n)*len(digits)*len(reg)} diagonal terms, normalized sign {(-1)**r}.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    for pair in ((2,1),(2,2),(4,1)):
        verify(*pair)
