"""Exact finite checks for the quadratic digit. Python standard library only."""
import itertools
import json

if not __debug__:
    raise RuntimeError("Enable assertions")

# independent multiplication table in the basis 1,w with w^2=w+1
table = ((0,0,0,0),(0,1,2,3),(0,2,3,1),(0,3,1,2))
def mul(a,b):
    return table[a][b]
def sq(a):
    return mul(a,a)
def pairing(u,v):
    # (-1)^Tr(v*u^2)
    return 1 if mul(v,sq(u)) in (0,1) else -1
F = range(4)

def matmul(A,B):
    cols=list(zip(*B))
    return [[sum(x*y for x,y in zip(row,col)) for col in cols] for row in A]
def scale(a,M):
    return [[a*x for x in row] for row in M]
def transpose(M):
    return list(map(list,zip(*M)))
def change(u,i,b):
    return u[:i] + (u[i]^b,) + u[i+1:]

def audit(d,a):
    h=d//2
    vectors=list(itertools.product(F,repeat=h))
    def matrix(f):
        return [[int(f(v,u)) for u in vectors] for v in vectors]
    ident=matrix(lambda v,u: v==u)
    def rho(c):
        return matrix(lambda v,u: v==tuple(mul(sq(c),b) for b in u))
    def n(i,x):
        return matrix(lambda v,u: v==change(u,i,x))
    def m(i,x):
        return matrix(lambda v,u: (v==u)*pairing(u[i],x))
    # P = twice the unitary implementer. No rounding, all matrix entries integral.
    P=matrix(lambda v,u: (v[1:]==u[:-1])*pairing(v[0],mul(a,u[-1])))
    assert matmul(P,transpose(P))==scale(4,ident)
    assert P[0][0]==1
    result=ident
    for _ in range(d):
        result=matmul(P,result)
    assert result==scale(2**d,rho(a))
    for c in (1,2,3):
        assert matmul(rho(c),P)==matmul(P,rho(c))
    laws=0
    for i,x in itertools.product(range(h),F):
        lower=n(i,x)
        upper=m(i,x)
        next_lower=n(i+1,x) if i+1<h else m(0,mul(a,x))
        next_upper=m(i+1,x) if i+1<h else n(0,mul(a,x))
        assert matmul(P,lower)==matmul(next_lower,P)
        assert matmul(P,upper)==matmul(next_upper,P)
        laws+=2
    # P_0 is the projector onto the upper marked line. The first
    # lower-slot average equals the next translated projector there.
    proj=matrix(lambda v,u: v==u==vectors[0])
    block=matrix(lambda v,u: v[1:]==u[1:])
    assert matmul(matmul(proj,block),proj)==proj  # block is 4 times the average
    assert matmul(block,proj)==matmul(matmul(matmul(P,proj),transpose(P)),proj)
    return laws

def prod(p,q):
    a,b,c=p
    x,y,z=q
    return (a^x,b^y^mul(a,x),c^z^mul(a,y)^mul(b,x))
def check_group(q):
    # Generate by all exact-degree-one and irreducible degree-two probes.
    linear={(a,0,0) for a in range(1,q)}
    reducible={prod(p,r) for p in linear for r in linear}
    quadratic={(a,b,0) for a in range(q) for b in range(1,q)} - reducible
    probes=linear|quadratic
    g={(0,0,0)}
    while True:
        new=g|{prod(p,r) for p in g for r in probes}
        if new==g:
            break
        g=new
    assert len(g)==q**3
    return dict(linear=len(linear),quadratic=len(quadratic),generated=len(g))

def check_quartic():
    """Check the two-grade Fourier normalization and reverse sign in Section 13."""
    X=list(itertools.product(F,repeat=4))
    Y=list(itertools.product(F,repeat=2))
    L={(0,i,0,0) for i in F}
    def plus(x,y):
        return tuple(a^b for a,b in zip(x,y))
    def mm(x,y):
        a,b,c,d=x
        h,i,j,k=y
        return (mul(a,h)^mul(b,j), mul(a,i)^mul(b,k),
                mul(c,h)^mul(d,j), mul(c,i)^mul(d,k))
    def inv(x):
        a,b,c,d=x
        det=mul(a,d)^mul(b,c)
        assert det
        return tuple(mul(z,sq(det)) for z in (d,b,c,a))
    def sigma(x):
        return tuple(map(sq,x))
    def sign(v,u):
        z=mm(v,sigma(u))
        return 1 if z[0]^z[3] in (0,1) else -1
    def perm(C,u):
        return mm(mm(C,u),inv(sigma(C)))
    def rect(x,b):
        h,k=x
        return (h,mul(h,sq(b)),k,mul(k,sq(b)))
    basis=[tuple(j if i==k else 0 for k in range(4))
           for i in range(4) for j in (1,2)]
    assert len({tuple(sign(x,w) for w in basis) for x in X})==256
    report=[]
    for p,q in itertools.product((1,2,3),repeat=2):
        if any((sq(z)^mul(q,z)^p)==0 for z in F):
            continue
        A=(0,p,1,q)  # multiplication by a root of Z^2+qZ+p
        assert len({perm(A,x) for x in X})==256
        # Orthogonality gives P^2 on every basis vector: the two
        # exponents cancel for precisely the target perm(A,x).
        for x in X:
            y=perm(A,x)
            assert all(sign(mm(A,x),w)==sign(mm(A,w),y) for w in basis)
        for h,k in Y[1:]:
            C=(h,mul(k,p),k,h^mul(k,q))
            assert all(sign(mm(A,x),w)==sign(mm(A,perm(C,x)),perm(C,w))
                       for x in basis for w in basis)
        overlap=sum(sign(mm(A,x),y) for x in L for y in L)
        assert overlap>0
        sums=[]
        for b in (1,2,3):
            C=plus(A,(b,0,0,b))
            marked={perm(C,x) for x in L}
            total=0
            for u in Y:
                if u[0]!=mul(b,u[1]):
                    continue
                U=rect(u,b)
                for w in Y:
                    W=rect(w,b)
                    z=mm(U,sigma(W))
                    assert z[0]==z[3]
                    total+=sum(sign(W,x) for x in marked if plus(x,U) in L)
            assert total>0
            sums.append(total)
        report.append(dict(constant=p,linear=q,overlap_numerator=overlap,
                           reverse_numerators=sums))
    assert len(report)==6
    return report


def main():
    laws=sum(audit(d,a) for d in (2,4) for a in (1,2,3))
    labels=[j for j in range(255) if 15*j%255]
    reps={min(j*4**k%255 for k in range(4)) for j in labels}
    assert len(reps)==60
    odd={str(u):9*4**(u-1) for u in (1,3)}
    assert sum(odd.values())+len(reps)==213
    quartics=check_quartic()
    regular=len(quartics)*15
    repeated=3*check_group(4)["quadratic"]
    total=len(reps)+sum(odd.values())+regular+repeated
    assert (regular,repeated,total,348-total)==(90,18,321,27)
    print(json.dumps(dict(operator_cases=6,intertwining_checks=laws,
        cubic_probes=check_group(4),tame_orbits=len(reps),odd_formula=odd,
        two_grade_Fourier=quartics,regular=regular,repeated=repeated,
        through_section_13=total,carried_to_section_14=348-total),indent=2))
if __name__=="__main__":
    main()


