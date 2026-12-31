"""On the period-eight chain use shift degree -> mask of source grades."""
from itertools import product
from collections import Counter
from S5a_checks import tate, traceSign

def rot(x,n):
    n%=8
    return (x>>n)|((x<<(8-n))&255)

def sign(x,y):
    return (-1)**((rot(x,3)&y).bit_count()%2)

def heisenberg():
    a=[sign(x,x) for x in range(256)]
    for _ in range(2):
        a=[sum(a[x]*a[x^z]*sign(x,x^z) for x in range(256)) for z in range(256)]
    return {k:x for k,x in enumerate(a) if x}

def add(*xs):
    d={}
    for x in xs:
        for n,a in x.items():
            d[n]=d.get(n,0)^a
    return {n:a for n,a in d.items() if a}

def mul(x,y):
    d={}
    for i,a in x.items():
        for j,b in y.items():
            d[i+j]=d.get(i+j,0)^(rot(a,j)&b)
    return {n:a for n,a in d.items() if a}

def power(x,n):
    y={0:255}
    for _ in range(n):
        y=mul(x,y)
    return y

def delta(x):
    return add({0:255},mul({24:255},power(x,4)))

def trace(x):
    return x.get(0,0).bit_count()%2

def symbols(r,a,b,c):
    G={-6:255,-4:3*a}
    Z=add({-r:3},{-r+1:b},{-r+2:c})
    B=add(G,Z)
    t=delta(B)
    if r==5:
        assert t[1]==255
        return trace(mul(B,power(t,4)))
    h=delta(G)
    inv=add(*(power(h,k) for k in range(4)))
    x=mul(inv,add(t,h))
    assert min(x)>=6-r and x.get(3,0) in (0,85,170,255)
    return a^trace(mul(Z,h))^trace(mul(B,x))

def octics():
    out=[]
    for g in (1,3):
        n=7-g
        for i,j in product(range(8 if g==1 else 4),range(2 if g==1 else 1)):
            chars=[0,i,2*i,4*j,4*i,4] if g==1 else [0,2*i,4*i,4]
            w=tate(n,traceSign(1+(1<<g),g,1,n),chars)
            out.append((g,i,j,w,(4*w+3*chars[g])%8))
    return out

def run():
    assert heisenberg()=={0:32768,85:32768,170:32768,255:-32768}
    results=[]
    for r in (1,3,5):
        for a,b,c in product(range(1+(r<5)),range(1+(r>=3)),range(1+(r==5))):
            results.append((r,a,b,c,symbols(r,a,b,c)))
    return results,octics()

if __name__=='__main__':
    print(run())
