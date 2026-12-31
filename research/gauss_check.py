"""Exact line test of the mixed transfer at break two over Q2.

Compute full Tate unit sums in unramified integer rings modulo 8 and
in equal-characteristic power-series rings modulo t^3. The two base
characters are the quadratic character of discriminant 8 and the line
taking 1+t to i. The additive arguments in both sums have denominator
the square of the chosen prime. Only their normalized responses are
compared. Coefficients lie in Z[zeta8], with zeta8^4 = -1.
"""
from itertools import permutations, product
import json
if not __debug__:
    raise RuntimeError("Enable assertions")

def addroot(s,e):
    s[e%4]+=1 if e%8<4 else -1

def rot(s,e):
    ans=[0]*4
    for j,x in enumerate(s):
        ans[(j+e)%4]+=x if (j+e)%8<4 else -x
    return ans

def audit(d,p):
    # The same irreducible polynomial defines the residue field and
    # an integral unramified presentation over the 2-adic integers.
    R=range(1<<d)
    def vec(x):
        return [(x>>i)&1 for i in range(d)]
    def times(x,y,modulus):
        z=[0]*(2*d-1)
        for i,a in enumerate(x):
            for j,b in enumerate(y):
                z[i+j]+=a*b
        for k in reversed(range(d,2*d-1)):
            for j,b in enumerate(vec(p)):
                z[k-d+j]-=b*z[k]
        return tuple(x%modulus for x in z[:d])
    def bits(x):
        return sum((a%2)<<i for i,a in enumerate(x))
    tab=[[bits(times(vec(x),vec(y),2)) for y in R] for x in R]
    def m(a,b):
        return tab[a][b]
    def orbit(a):
        z=[]
        for _ in range(d):
            z.append(a)
            a=m(a,a)
        return z
    tr=[]
    for a in R:
        t=0
        for r in orbit(a):
            t^=r
        assert t in (0,1)
        tr.append(t)
    inv={a:tab[a].index(1) for a in R if a}
    teich={}
    for a in inv:
        u=vec(a)
        for _ in range(3*d):
            u=times(u,u,8)
        teich[a]=u
        assert bits(u)==a
    perms=[(perm,(-1)**sum(perm[i]>perm[j] for i in range(d) for j in range(i+1,d)))
           for perm in permutations(range(d))]
    def mixed(u):
        cols=[times(u,vec(1<<i),8) for i in range(d)]
        norm=0
        for perm,sgn in perms:
            prod=sgn
            for i,j in enumerate(perm):
                prod*=cols[i][j]
            norm+=prod
        assert norm%2==1
        phase=sum(cols[i][i] for i in range(d))
        a=bits(u)
        first=m(inv[a],bits([(v-w)//2 for v,w in zip(u,teich[a])]))
        return first,phase+(0 if norm%8 in (1,7) else 4)
    def equal(a,b,c):
        x,y,z=1,0,0
        for h,i,j in zip(orbit(a),orbit(b),orbit(c)):
            x,y,z=m(x,h),m(x,i)^m(y,h),m(x,j)^m(y,i)^m(z,h)
        assert x==1 and y<=1 and z<=1
        return m(inv[a],b),4*tr[c]-2*(y+2*z)
    def sums(items):
        vals=[[0]*4 for _ in R]
        for w,e in items:
            for a in R:
                addroot(vals[a],e+4*tr[m(w,a)])
        assert any(vals[0])
        return vals
    left=sums(mixed(u) for u in product(range(8),repeat=d) if bits(u))
    right=sums(equal(a,b,c) for a,b,c in product(R,repeat=3) if a)
    for a in R:
        x=y=0
        for b in orbit(a):
            x,y=x^b,y^m(x,b)
        assert x<=1 and y<=1
        e=x+2*y  # exponent of 1+T in the normalized polynomial modulo T^3
        assert left[a]==rot(left[0],2*e)
        assert right[a]==rot(right[0],2*e)
    return dict(degree=d,modulus=p,units_per_ring=(2**d-1)*4**d,
                digits=len(R),mixed_denominator=left[0],equal_denominator=right[0])

if __name__=='__main__':
    print(json.dumps([audit(d,p) for d,p in enumerate((3,7,11,19),1)],indent=2))

