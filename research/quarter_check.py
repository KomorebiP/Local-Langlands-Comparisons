"""Matrix checks and finite unit generation. Uses only Python standard library."""
from itertools import product
import json
from digit_check import F, mul, sq, pairing, matmul, transpose, scale, change
if not __debug__:
    raise RuntimeError('Enable assertions')
U=(1,2,3)
X=list(product(F,repeat=2))
def matrix(f):
    return [[int(f(v,u)) for u in X] for v in X]
def shift(i,k):
    return matrix(lambda v,u:v==change(u,i,k))
def mod(i,k):
    return matrix(lambda v,u:(u==v)*pairing(u[i],k))
def perm(h):
    return matrix(lambda v,u:v==tuple(mul(sq(h),x) for x in u))
def quarter():
    checks=0
    for a,c in product(U,repeat=2):
        h=mul(a,sq(c))
        # Twice the quarter switch in grades 1,x,x^2/c,x^3/c.
        P=matrix(lambda v,u:(v[1]==u[0])*pairing(v[0],mul(h,u[1])))
        Q=matmul(P,P)
        assert Q[0][0]==1 and matmul(Q,Q)==scale(16,perm(h))
        for r in U:
            assert matmul(P,perm(r))==matmul(perm(r),P)
        for k in F:
            for f,g in [(shift(0,k),shift(1,k)),(mod(0,k),mod(1,k)),
                        (shift(1,k),mod(0,mul(h,k))),(mod(1,k),shift(0,mul(h,k)))]:
                assert matmul(P,f)==matmul(g,P)
        for p,q in X:
            row=matmul(shift(0,p),mod(0,q))
            col=[[int(v==u^p)*pairing(u,q) for u in F] for v in F]
            left=matmul(row,P)[0][0]
            for r in U:
                # Twice the column operator, followed in reverse by the inverse displacement.
                W=[[pairing(mul(r,v),mul(a,u)) for u in F] for v in F]
                right=matmul(transpose(W),transpose(col))[0][0]
                assert left*right==1
                checks+=1
    assert checks==432
    return checks

def move():
    counts=[]
    for a,b in product(U,F):
        if b==a:
            continue
        h=a^b
        total=0
        for p,r in X:
            if b and p!=mul(h,r):
                continue
            for z in F:
                # z E21 + (p,r) (1,h^2) lies in F4 E12.
                if p or mul(r,sq(h)) or z^r:
                    continue
                for x,y in (X if b else [(0,0)]):
                    total+=pairing(z,mul(x,sq(h)))
        assert total==(16 if b else 1)
        counts.append(total)
    return counts

def jetmul(a,b,n):
    z=0
    for i in range(n+1):
        if (a>>i)&1:
            z^=b<<i
    return z&((1<<(n+1))-1)
def probes(n):
    # 1+T, 1+T+T^2, and (only at n=5) 1+T^5.
    A=[3,7]+([33] if n==5 else [])
    group={1}
    while True:
        new=group|{jetmul(a,b,n) for a in group for b in A}
        if new==group:
            break
        group=new
    assert group==set(range(1,1<<(n+1),2))
    return len(group)
def census():
    # Formula checks, independent of the analytic phase arguments.
    quarter=len({(a,c,l) for a,c,l in product(U,repeat=3)})
    quadratic=60+9+90+18+quarter+144
    quartic=(16-4)//4*((256-16)//2+15**2)
    regular=(256-16)//8*255
    scalar=sum([30,1,5,4,73,16,98,64])
    assert (quadratic,quartic,regular,scalar)==(348,1035,7650,291)
    nonscalar=quadratic+quartic+regular
    assert nonscalar==9033 and nonscalar+scalar==9324
    labels = [{(i*2**j) % 15 for j in range(4)} for i in (1,3,7)]
    assert all(len(S)==4 for S in labels)
    assert set.union(*labels)=={a for a in range(15) if (4*a)%15!=a}
    covered = 30 + 1 + 4 + len(labels) + 64
    left = {2:5, 4:73-len(labels), 5:16, 6:98}
    assert covered==102 and sum(left.values())==189 and sum(left.values()) + covered==scalar
    # Split count using the torsion formula of Geometry-route section 1.
    def one(q,w):
        return (q-1)**2*(q**(w-1)-(q**(w//2-1) if w%2==0 else 0))
    split={1:one(2,8)}
    for t in (2,4,8):
        n=one(2**t,8//t)-one(2**(t//2),8//t)
        assert n%t==0
        split[t]=n//t
    assert sum(split.values())==nonscalar+scalar
    centered=sum((8//t)*v for t,v in split.items())
    assert centered==11802
    return dict(split_orbits=split,centered=centered,scalar_included=covered,combined=nonscalar+covered,remaining_by_swan=left,
                quarter=quarter,quadratic=quadratic,quartic=quartic,
                regular=regular,scalar=scalar,nonscalar=nonscalar,total=nonscalar+scalar)
if __name__=='__main__':
    print(json.dumps(dict(family_formulas=census(),matched_products=quarter(),moving_numerators=move(),
        high_probe_group_sizes=[probes(i) for i in range(1,6)]),indent=2))

