"""Exhaustive characteristic-two Tate sums for S6q-monomials.md."""
from collections import Counter
from itertools import permutations, product
from S6pm_probes import k, units, mul, tr, characters


def conv(a,b,n=3):
    v=[0]*n
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            if i+j<n:
                v[i+j]^=mul(x,y)
    return tuple(v)


def inv(a,n):
    v=[mul(a[0],a[0])]
    for i in range(1,n):
        s=0
        for j in range(1,min(len(a),i+1)):
            s^=mul(a[j],v[i-j])
        v.append(mul(v[0],s))
    return tuple(v)


def add(a,b):
    return tuple(x^y for x,y in zip(a,b))


zero=(0,0,0)
one=(1,0,0)
y=(0,1,0)


def norm(poly,x,r):
    """Compute N(1+x*z^r) by determinant for z^d=sum poly[i]*z^i mod prime^3."""
    d=len(poly)
    A=[]
    for i in range(d):
        v=[zero]*d
        v[i]=(x,0,0)
        for _ in range(r):
            top=v[-1]
            v=[zero]+v[:-1]
            for a in range(d):
                v[a]=add(v[a],conv(top,poly[a]))
        v[i]=add(v[i],one)
        A.append(v)
    value=zero
    for p in permutations(range(d)):
        prod=one
        for i,j in enumerate(p):
            prod=conv(prod,A[i][j])
        value=add(value,prod)
    assert value[0]==1
    return value


def field(j,diag=False):
    """Conductor, differential unit, polynomials over u and v, prime norm units."""
    if diag:
        assert j==1
        return 3,inv((1,1),3),[y],[y],one,one
    if j==1:
        return (7,inv((1,0,0,1),7),[(0,1,1),zero,zero],
                [y,y,y],(1,1,1),one)
    d=j^1
    diff=conv((j,),inv(conv((d,1,0,0,j),(d,1),8),8),8)
    return (8,diff,[(0,d,mul(j,d)),(0,1,j),zero,zero],
            [(0,d,0)]+[(0,j,0)]*3,(1,j,mul(j,j)),one)


def distribution(data):
    """Additive signs grouped by the two norms of all unit classes."""
    n,diff,f,g,_,_=data
    factors={(r,x):(norm(f,x,r),norm(g,x,r)) for r in range(1,n) for x in k}
    counts=Counter()
    # Factor each principal unit as an ordered product of 1+x_r*z^r.
    for digits in product(k,repeat=n-1):
        a=b=one
        w=list(diff)
        for r,x in enumerate(digits,1):
            if x:
                fa,fb=factors[r,x]
                a,b=conv(a,fa),conv(b,fb)
                for i in range(n-1,r-1,-1):
                    w[i]^=mul(x,w[i-r])
        for s in units:
            counts[s,a,b]+=(-1)**tr(mul(s,w[n-1]))
    return counts


def tate(data,counts,h,ell,sign,c):
    n,_,_,_,pu,pv=data
    def exponent(a,b):
        primary=ell[a[1]]+2*tr(mul(h,a[2]))
        test=tr(b[1])+2*(int(b[1]!=0)^tr(b[2]))
        return (primary+sign*test)%4
    numer={s:[0]*4 for s in units}
    for (s,a,b),total in counts.items():
        numer[s][-exponent(a,b)%4]+=total
    e=mul(c,c)
    for s in units:
        if s!=e:
            assert numer[s][:2]==numer[s][2:]
    x,y0=numer[e][0]-numer[e][2],numer[e][1]-numer[e][3]
    assert x*x+y0*y0==4**n
    k0=[(2**n,0),(0,2**n),(-2**n,0),(0,-2**n)].index((x,y0))
    shift={3:3,7:9,8:12}[n]
    assert shift%3==0
    degree={3:4,7:12,8:16}[n]
    return (k0+shift*exponent(pu,pv))%4, (-(e-1)*degree)%3


def main():
    checked=0
    for j in units:
        rows=[field(j)]
        if j==1:
            rows.append(field(j,True))
        fields=[(row,distribution(row)) for row in rows]
        for c in (2,3):
            h=mul(c,j)
            for ell in characters(j,c):
                for sign in (1,-1):
                    parts=[tate(row,counts,h,ell,sign,c) for row,counts in fields]
                    # Primary and test centering, then the independent residue twist.
                    ans=(sum(p[0] for p in parts)+3*ell[j]+2)%4
                    expected={1:0,c:2-ell[c],mul(c,c):sign-ell[1]}[j]
                    assert ans==expected%4
                    for tau in range(3):
                        assert tau*(sum(p[1] for p in parts)-(c-1))%3==0
                        checked+=1
    assert checked==144
    print("72 centered entries and all 72 Frobenius mates verified.")


if __name__=="__main__":
    main()
