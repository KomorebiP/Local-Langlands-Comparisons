"""Direct Tate sums for all matching monomial labels. Phases are powers of i and of a cube root."""
from S6q_monomials import k, units, mul, tr, characters, field, distribution
from functools import lru_cache


@lru_cache(None)
def residues(j, diag, n):
    _, f, pu, pv, nu, nv = field(j, diag)
    return distribution((n, f[:n], pu, pv, nu, nv)), nu, nv


def root(j, diag, n, ell, sign, tau):
    counts, nu, nv = residues(j, diag, n)
    D = 0 if diag else (2 if j == 1 else 4)
    shift = n + D
    degree = 4 if diag else (12 if j == 1 else 16)
    # Index consists of i exponent followed by cube-root exponent.
    def phase(a,b):
        primary = ell[a[1]] + 2*tr(mul(j,a[2]))
        test = tr(b[1]) + 2*(int(b[1]!=0)^tr(b[2]))
        return (primary+sign*test)%4
    numer = [[0]*4 for _ in range(3)]
    for (s,a,b),m in counts.items():
        numer[-tau*(s-1)*degree%3][-phase(a,b)%4] += m
    # Reduce the third cube root using 1+omega+omega^2=0.
    g = [(r[0]-r[2], r[1]-r[3]) for r in numer]
    reduced = tuple(tuple(a-b for a,b in zip(r,g[2])) for r in g[:2])
    for i, power in enumerate(((1,0),(0,1),(-1,0),(0,-1))):
        for r, pair in enumerate(((1,0),(0,1),(-1,-1))):
            if reduced == tuple(tuple(a*b*2**n for a in power) for b in pair):
                lead = (j^1) if j!=1 else 1
                return (i+shift*phase(nu,nv))%4, (r+shift*tau*(lead-1))%3
    raise AssertionError(g)


def primary_standard(j,ell):
    # From all three digits in the raw quartic sum, with beta only.
    a = 0j
    for s in units:
        for b in k:
            for y in k:
                val = mul(s,j,mul(j,j)^mul(j,b)^y)
                a += 1j**((2*tr(val)-ell[b]-2*tr(mul(j,y)))%4)
    return (1,1j,-1,-1j).index(a/8)


def main():
    checked = 0
    for j in units:
        for ell in characters(j,1):
            U = primary_standard(j,ell)
            assert U == (0 if ell[j]==0 else ell[1] if j!=1 else ell[2])
            for sign in (1,-1):
                for tau in range(3):
                    if j==1 and ell[1]==2 and tau==0:
                        continue  # Frobenius-fixed inertia
                    if j!=1:
                        i,r = root(j,False,7,ell,sign,tau)
                        sw, power = 11,1
                        factor = ell[1] if ell[1]==(sign+ell[j])%4 else 2
                        expected_r = tau*(j-1)
                    else:
                        s, = (s for s in k if all(
                            (ell[x]+sign*tr(x)+2*(x!=0))%4==2*tr(mul(s,x))
                            for x in k))
                        i,r = root(j,False,6,ell,sign,tau)
                        a,b = root(j,True,2 if s else 1,ell,sign,tau)
                        i,r = i+a,r+b
                        sw,power = (10,2) if s else (9,3)
                        factor = -sign if s else sign
                        expected_r = -tau*(s-1) if s else 0
                    assert (r-expected_r)%3==0
                    # Work modulo 16, counting powers of exp(pi*i/8).
                    for test in range((-sign)%4,16,4):
                        for large in range(ell[j],16,4):
                            raw = 4*i+sw*(large+2*test)
                            corrected = raw-power*(4*U+3*large)
                            expected = 4*factor+(0 if sw==10 else 2*test)
                            assert (corrected-expected)%16==0, (j,ell,sign,tau,sw,i,r,U)
                    checked += 1
    assert checked==68
    print("34 entries and 34 Frobenius mates verified, all centered shifts.")


if __name__ == "__main__":
    main()
