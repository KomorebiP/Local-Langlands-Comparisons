"""Exact GJ sums after one Fourier transform for the 28 torsion-one families.
Coordinates in F2[[u]] are bit masks. All phases below are exponents modulo 48.
"""

from itertools import product
from pathlib import Path

import csv
DIR=Path(__file__).resolve().parents[2]/"companion"/"supplement"
I=(1,0,0,1)
N=16
def add(x,y):
    return tuple(a^b for a,b in zip(x,y))
def mul(x,y):
    a=0
    while y:
        if y&1: a^=x
        x<<=1
        y>>=1
    return a&65535
def inv(x):
    assert x&1
    a=1
    for j in range(1,N):
        a^=mul(a,x)&(1<<j)
    return a
def prod(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return (mul(a,e)^mul(b,g),mul(a,f)^mul(b,h),mul(c,e)^mul(d,g),mul(c,f)^mul(d,h))
def det(x):
    a,b,c,d=x
    return mul(a,d)^mul(b,c)
def power(x,k):
    ans=I
    for _ in range(k): ans=prod(ans,x)
    return ans
def adj(x):
    a,b,c,d=x
    return (d,b,c,a)
def mask(pi,k):
    # tr(pi^-k X) at constant coefficient, using u^k pi^-k
    m=power(tuple(mul(x,inv(det(pi)>>1)) for x in adj(pi)),k)
    def tr(x):
        a,b,c,d=prod(m,x)
        return ((a^d)>>k)&1
    return tr
def typ(r,A,B):
    pi=(0,B<<1,1,A<<1)
    m=(r+1)//2
    tr=mask(pi,r)
    j=add(I,pi)
    def strict(x):return 24*tr(add(I,x))
    n=1<<(m-1)
    # n=1,2,4. 1+pi generates the units modulo U^m.
    residue=strict(power(j,n))
    def pair(x):
        for l in range(n):
            diff=add(x,power(j,l))
            if not any(v & ((1<<((m+1-e)//2))-1) for v,e in zip(diff,(0,-1,1,0))):
                u=power(j,8-l)
                return l,strict(prod(x,u))
        raise ValueError(x)
    b=tuple(v>>1 for v in power(pi,2))
    prime=pair(b)
    center=pair((3,0,0,3))
    assert pair((9,0,0,9))==(0,0)
    assert (2*center[0])%n == 0
    assert pair((5,0,0,5)) == (0, (2*center[1]+(2*center[0]//n)*residue)%48)
    return pi,m,tr,n,j,residue,prime,center

def ch(x,a,b):
    assert x&1
    l=(x>>1)&3
    return (a*l+24*b*(((x>>3)^(l==3))&1))%48

def digits(m):
    h=[(0,0,0,0)]
    for d in range(m,7):
        for i in (0,1):
            v=[0,0,0,0]
            v[2*((i+d)%2)+i]=1<<((i+d)//2)
            h += [add(x,v) for x in h]
    return h

def phase(hist):
    # A sum of fourth roots times a fixed eighth root, in Z[i].
    a,b=hist[0]-hist[2],hist[1]-hist[3]
    assert a or b
    assert not a*b or abs(a)==abs(b)
    return {(1,0):0,(1,1):6,(0,1):12,(-1,1):18,(-1,0):24,
            (-1,-1):30,(0,-1):36,(1,-1):42}[((a>0)-(a<0),(b>0)-(b<0))]

def roots(r,A,B):
    pi,m,tr,n,j,residue,pr,ct=typ(r,A,B)
    vec=[(add(I,x),tr(x)) for x in digits(m)]
    Ls=[residue//n+48*i//n for i in range(n)]
    def value(h,l):return (h[0]*l+h[1])%48
    data={l:{} for l in Ls}
    for a,b in product(range(0,48,12),range(2)):
        k=max(r,6 if b else (4 if a%24 else (2 if a else 0)))
        t=mask(pi,k)
        mult=1
        for _ in range(k):mult=mul(mult,inv(det(pi)>>1))
        hs=[]
        for e in range(n):
            P=power(j,e)
            h=[0]*4
            for U,bit in vec:
                Y=prod(P,U)
                h[(2*(bit^t(Y))-ch(mul(det(Y),mult),a,b)//12)%4]+=1
            hs.append(h)
        for l in Ls:
            coeff=[0]*8
            for e,h in enumerate(hs):
                for f,c in enumerate(h):
                    coeff[(2*f-e*l//6)%8]+=c
            p=[coeff[i]-coeff[i+4] for i in range(4)]
            w=next(i for i,x in enumerate(p) if x)
            assert all(not x or i in {w,w+2} for i,x in enumerate(p))
            sign=phase([p[w],p[w+2] if w<2 else 0,0,0])
            data[l][a,b]=(k,(6*w+sign+k*(value(pr,l)//2))%48)
    for l in Ls:yield l,value(ct,l),data[l]

def rows():
    for r in [1,3,5]:
        for A,B in product(([8] if r==1 else [8,1]),([1,3] if r==5 else [1])):
            for l,t,tab in roots(r,A,B):
                for f in range(0,48,12) if r==1 else ([0,12] if r==3 else [0]):
                    def W(a,b):return tab[(a+f)%48,b^1]
                    J=W(0,0)[1]
                    line=(-t-2*f)%48
                    raw=[J,line,*((W(x,0)[1]-J)%48 for x in (24,36,12))]
                    qs=[]
                    for h,y in ((24,0),(0,0),(12,-3),(36,3)):
                        k,g=W(h,1)
                        qs.append((k,(g+(6-k)*(24+y))%48))
                    pivot=next(g for k,g in qs if k%2)
                    first=True
                    for k,g in qs:
                        if k%2:
                            v=(2*g+(J if k==1 else 0) if first else g-pivot)%48
                            first=False
                        else:v=g
                        raw.extend((18+k,v))
                    yield (r,A,B,l,f),tuple(raw)

def archived():
    with (DIR/'swan-six-comparison.csv').open() as stream:
        tbl={}
        for d in csv.DictReader(stream):
            if d['torsion']=='1':
                assert d['split_48']==d['arithmetic_48']
                tbl[d['coordinate'],d['quartic']]=(int(d['pair_swan']),int(d['split_48']))
    with (DIR/'swan-six-unequal.csv').open() as stream:
        for d in csv.DictReader(stream):
            if d['torsion']=='1':
                yield d['coordinate'],(2*int(d['I_24']),2*int(d['line_24']),24*int(d['alpha']),
                  2*int(d['cubic_i_24']),2*int(d['cubic_minus_i_24']),
                  *(a for j in ('R0','R1','Cplus','Cminus') for a in tbl[d['coordinate'],j]))
if __name__=='__main__':
    if not __debug__: raise RuntimeError("Run with assertions enabled")
    a,b=dict(rows()),dict(archived())
    assert len(a)==len(b)==len(set(a.values()))==28
    assert set(a.values())==set(b.values())
    by_record={v:k for k,v in b.items()}
    print("All 28 distinct torsion-one signatures and 112 contact expressions agree.")
    for k,v in a.items(): print(k,by_record[v])

