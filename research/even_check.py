"""Exact UAI4-6 finite checks over F_2. Use Python 3.12, standard library."""
from check import eq, mul, zero_poly
from itertools import product
import json

def operator(n):
    # Integer twisted algebra in the power basis of T(v), a=1 by cyclic relabelling.
    # Multiply on the left by sum T(v)^(-1). Its coefficient at x from x+v
    # has sign B(v,v)+B(v,x+v)=B(v,x).
    size=1<<n
    coeff=[1]+[0]*(size-1)
    signs=[1-2*(x.bit_count()%2) for x in range(size)]
    rot=[(x>>1)|((x&1)<<(n-1)) for x in range(size)]
    for _ in range(n):
        coeff=[sum(coeff[x^v]*signs[rot[v]&x] for v in range(size)) for x in range(size)]
    base=1<<((n*n-1)//2)
    eq(coeff,[base]+[0]*(size-2)+[-((-1)**((n-1)//2))*base])
    return [n,coeff[0],coeff[-1]]

def coords_at(w):
    mask=(2<<w)-1
    orders=[1<<((w//i).bit_length()) for i in range(1,w+1,2)]
    coords={}
    for a in product(*(range(o) for o in orders)):
        x=1
        for j,k in enumerate(a):
            for _ in range(k): x=mul(x,1+(2<<(2*j)),mask)
        if x in coords: raise AssertionError(x)
        coords[x]=a
    eq(sorted(coords),list(range(1,mask+1,2)))
    D=orders[0]
    for a in coords.values():
        def phase(x):
            return sum(k*j*(D//o) for k,j,o in zip(a,coords[x],orders))%D
        if phase(1+(1<<w))==0: continue
        A=0
        for j in range(w//2+1,w+1):
            v=phase(1+(1<<j))
            if v not in (0,D//2): raise AssertionError(v)
            A|=(v//(D//2))<<(w-j)
        yield D,A,{x:phase(x) for x in coords}

def even(w):
    a=w//2
    count=end=0
    lower=list(coords_at(a))
    models=set()
    for D,A,H in coords_at(w):
        count+=1
        models.add(A)
        b=A+(1<<a)
        F=(H[b]-H[A])%D
        eq((2*F)%D,D//2)
        high=[(H[x],1) for x in H if x>>w]
        zero_poly(high+[(H[A],1<<(a-1)),(H[b],1<<(a-1))],D)
        for E,_,L in lower:
            # R = Euler(K_X K_Y)/Euler(K_X) = -K_X(f) K_Y(A).
            # Independently sum over all degree-w polynomials for the numerator.
            shift=(D//2+F+L[A]*(D//E))%D
            lhs=[(H[x]+L[x% (2<<a)]*(D//E),1) for x in H if x>>w]
            zero_poly(lhs+[(p+shift,-1) for p,v in high],D)
            end+=1
    eq(len(models),1<<(a-1))
    eq(count,1<<(w-1))
    return dict(w=w,labels=count,models=len(models),endpoint_products=end)

def modpoly(x,y):
    while x.bit_length()>=y.bit_length():
        x^=y<<(x.bit_length()-y.bit_length())
    return x

def reverse(d):
    S=1<<d
    irreds=[x for x in range(S+1,2*S,2)
            if all(modpoly(x,y) for y in range(3,2<<(d//2),2))]
    m=(d-1)//2
    mask=(2<<m)-1
    # Subgroup by explicit closure via reduced binary products, restricted to degree 2s.
    size=None
    if d%2==0:
        q=(2<<(d//2))-1
        span={1}
        for y in irreds:
            for x in list(span):
                t=mul(x,y,q)
                while t not in span:
                    span.add(t)
                    t=mul(t,y,q)
            if len(span)==1<<(d//2): break
        size=len(span)
        eq(size,1<<(d//2))
    seen=set()
    for x in irreds:
        g=int(bin(x)[2:][::-1],2)
        key=(x&mask,g&mask)
        if key in seen: raise AssertionError((x,g,key))
        seen.add(key)
    if d==4: eq([x for x in irreds if x&2==0],[25])
    return dict(d=d,irreds=len(irreds),generated=size)

def ranks():
    counts=[0]*4
    for h in range(2,13):
        for s in range(2,24):
            n=h*s-1
            for r in range(1,n//2+1):
                for v in range(r//h+1,(r-1)//(h-1)+1):
                    c=h*v-r
                    if not (s*r<n*v and 2*v<=c*s): raise AssertionError((h,s,r,v))
                    if 2*v==c*s: eq((c,2*v),(1,s))
                    if c>=2: eq(2*h*((v//c+1)//2)<=r,True)
                    counts[int(2*v==c*s)]+=1
                    for j in range(1,r+1):
                        i=(j+h-1)//h
                        k=h*i-j
                        shift=n*((j*v+r-1)//r)-j*s
                        if 2*shift<=s: eq((k,2*i,c,2*v,j),(1,s,1,s,r))
                        if shift<=s: eq(k,1)
                        counts[2]+=1
                    counts[3]+=1
    return dict(strict=counts[0],endpoint=counts[1],matrix_terms=counts[2],total=counts[3])

if __name__=="__main__":
    print(json.dumps(dict(operators=[operator(n) for n in range(3,10,2)],
                          even=[even(w) for w in range(2,11,2)],
                          reverse=[reverse(d) for d in range(2,17)],
                          ranks=ranks()),indent=2))

