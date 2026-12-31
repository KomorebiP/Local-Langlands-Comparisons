"""Exact finite checks of UAI1-3, Python 3.12."""
from itertools import product
from collections import Counter
from fractions import Fraction as Q
import json

def eq(x,y):
    if x!=y: raise AssertionError((x,y))

def mul(x,y,mask):
    z=0
    while y:
        if y&1: z^=x
        x<<=1
        y>>=1
    return z&mask

def zero_poly(terms,d,p=2):
    # At a primitive root of prime power order d all p translates agree.
    c=Counter()
    for i,v in terms: c[i%d]+=v
    for i in range(d-d//p): eq(c[i],c[i+d//p])

def binary(w):
    mask=(2<<w)-1
    orders=[1<<((w//i).bit_length()) for i in range(1,w+1,2)]
    D=orders[0]
    coords={}
    for a in product(*(range(o) for o in orders)):
        x=1
        for j,k in enumerate(a):
            for _ in range(k): x=mul(x,1+(2<<(2*j)),mask)
        if x in coords: raise AssertionError(x)
        coords[x]=a
    eq(sorted(coords),list(range(1,mask+1,2)))
    roots={x:[] for x in coords}
    As=set()
    for a in coords.values():
        def phase(x): return sum(k*j*(D//o) for k,j,o in zip(a,coords[x],orders))%D
        if phase(1+(1<<w))==0: continue
        for x in coords: roots[x].append(phase(x))
        A=0
        for j in range(w//2+1,w+1):
            v=phase(1+(1<<j))
            if v not in (0,D//2): raise AssertionError(v)
            A|=(v//(D//2))<<(w-j)
        As.add(A)
        zero_poly([(phase(x),1) for x in coords if x>>w]+[(phase(A),1<<(w//2))],D)
    eq(len(As),1<<(w//2))
    for x,L in roots.items():
        eq(len(L),1<<(w-1))
        val=(1<<w)*(x==1)-(1<<(w-1))*((x&((1<<w)-1))==1)
        zero_poly([(v,1) for v in L]+[(0,-val)],D)
    return dict(w=w,primitive=len(roots[1]),elements=len(roots),models=len(As))

def newton(w,h):
    n=h*w+1
    for A in range(1,1<<(w//2+1),2):
        c=[Q(0)]*(n+1)
        for i in range(w//2+1):
            c[n-h*i]=-Q((A>>i)&1,2**(w-i))
        c[n-1]+=2**(n*w+n+1)
        tr=[Q(n)]
        for j in range(1,n+1):
            tr.append(-j*c[j]-sum(c[i]*tr[j-i] for i in range(1,j) if c[i]))
        for i in range(w//2+1,w+1):
            z=tr[h*i+1]*(2**i)
            eq(z.denominator,1)
            eq((z.numerator+h*i*((A>>(w-i))&1))%2,(A>>(w-i))&1)
    return n

def scalars(p,b,y):
    M=p**(y+1)
    def table(k):
        d=p**(k+1)
        roots={pow(a,p**k,d) for a in range(1,p)}
        data={t*pow(1+p,j,d)%d:j for t in roots for j in range(p**k)}
        eq(len(data),(p-1)*p**k)
        return data
    lb,ly=table(b),table(y)
    def linear(k,L,c):
        j=k//2+1
        a=(c*L[1+p**j])%(p**k)
        eq(a%(p**(j-1)),0)
        return a//(p**(j-1))
    total=0
    for i,j in product(range(1,p**b),range(1,p**y)):
        if i%p==0 or j%p==0: continue
        B=linear(b,lb,i)
        D=linear(y,ly,j)
        # beta=B/p^b, delta=D/p^y. d0=-delta.
        t=(1-B*pow(D,-1,M)*p**(y-b))%M
        def logb(u): return lb[u%(p**(b+1))]
        rhs=(p**(y-b)*B-p**(y+1-b)*i*(logb(-D)+logb(t))+p*j*ly[t])%M
        base=[(p*j*v+u+rhs,-1) for u,v in ly.items()]
        joint=[(p*j*v+u-p**(y+1-b)*i*logb(u),1) for u,v in ly.items()]
        zero_poly(base+joint,M,p)
        total+=1
    return dict(p=p,b=b,y=y,count=total)

if __name__=='__main__':
    levels=range(1,10,2)
    result={'binary':[binary(w) for w in levels],
            'newton_ranks':[[newton(w,h) for h in range(1,7)] for w in levels],
            'scalar_pairs':[scalars(*t) for t in [(3,1,2),(3,2,3),(5,1,2)]]}
    print(json.dumps(result,indent=2))
