"""Deterministic tests of finite identities in Character-twists and Prime-power-test."""
from math import gcd
from itertools import product
from collections import Counter
from functools import lru_cache
import json

def require(ok, message):
    if not ok:
        raise ArithmeticError(message)

# Exact reduction in Z[zeta_N].
def divide(a,b):
    rem=list(a)
    out=[0]*max(0,len(a)-len(b)+1)
    for i in reversed(range(len(out))):
        out[i]=rem[i+len(b)-1]
        for j,v in enumerate(b):
            rem[i+j]-=out[i]*v
    return out,rem[:len(b)-1]

@lru_cache(None)
def cyclo(n):
    a=[-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d==0:
            a,r=divide(a,cyclo(d))
            require(not any(r),"cyclotomic recursion")
    return a

def val(a,N):
    return divide([a[j] for j in range(N)],cyclo(N))[1]

def multiply(a,b,N):
    c=Counter()
    for j,x in a.items():
        for k,y in b.items(): c[(j+k)%N]+=x*y
    return c

def twist_check(p,h,n):
    # psi(x) = e^{2pi i x/p} on integral representatives, conductor p Z_p.
    # L = p^(h+1) is the exact digit window for unit inputs to psi(p^-h x).
    L=p**(h+1)
    b=n-1
    order=L-L//p
    N=(p-1)*L
    unit=[x for x in range(L) if x%p]
    digit=p**h
    generator=next(g for g in unit if len({pow(g,i,L) for i in range(order)})==order)
    logs={pow(generator,i,L):i for i in range(order)}
    tests=terms=negative=0
    # Primitive characters on the units. The center has tame exponent one.
    for power in range(order):
        if power%p==0: continue
        def chi(x): return (logs[x%L]*power*(N//order))%N
        d=chi(1+digit)//(N//p)
        require(d and chi(1+digit)==d*(N//p),"last digit")
        def psi(x): return (x*(p-1))%N
        omega=-logs[d]*(N//(p-1))
        D=Counter((chi(y)+psi(-d*y))%N for y in unit if y%p==1)
        G=Counter((psi(x)-chi(x))%N for x in unit)
        Gstar=Counter({(-x)%N:c for x,c in G.items()})
        require(val(multiply(G,Gstar,N),N)==val(Counter({0:L}),N),"Gauss norm")
        expected=D
        for unused in range(n):
            expected=multiply(expected,G,N)
        for alpha in range(p):
            # Enumerate the independent, scaled top entries of C, then k.
            # Column j+1 is scaled by digit^j so elimination uses units only.
            z=Counter()
            for entries in product(unit,repeat=b-1):
                piv=[d]
                factor=1
                for x in entries:
                    factor=-factor*pow(piv[-1],-1,L)%L
                    piv.append(factor*x%L)
                if any(x%p!=d for x in piv): continue
                factor=-factor*pow(piv[-1],-1,L)%L
                for k in unit:
                    last=factor*pow(k,-1,L)%L
                    if last%p!=d: continue
                    v=piv+[last]
                    prod=1
                    for x in v: prod=prod*x%L
                    # Entry (n,1) in d times the inverse lower factor.
                    bottom=d*pow(-digit,b,L)*pow(prod,-1,L)%L
                    sign=alpha*(bottom//p)*(N//p)
                    z[(chi(k)+omega+sign+psi(sum(v[1:])))%N]+=1
            terms+=sum(z.values())
            require(sum(z.values())==(L//p)**b,"support cardinality")
            predicted=omega-(alpha*pow(d,-1,p)*(N//p) if n==2 and h==1 else 0)
            actual=Counter({(i+chi((-1)**b))%N:L*x for i,x in z.items()})
            wanted=Counter({(i+predicted)%N:x for i,x in expected.items()})
            require(val(actual,N)==val(wanted,N),"phase mismatch")
            if n==2 and h==1 and alpha:
                omit=Counter({(i+omega)%N:x for i,x in expected.items()})
                require(val(actual,N)!=val(omit,N),"missed boundary")
                negative+=1
            tests+=1
    return dict(p=p,h=h,n=n,characters_and_types=tests,support_terms=terms,
                missing_sign_rejected=negative)

def phase_test(ranks,torsions,conductors):
    # Phase exponents in Z/m. Ascending edge order.
    m=ranks[-1]
    edges=[(i,j) for i in range(len(ranks)) for j in range(i)]
    a=dict(zip(edges,conductors,strict=True))
    e=[d//t for d,t in zip(ranks,torsions)]
    for (i,j),x in a.items():
        require(x%torsions[i]==x%torsions[j]==0,"endpoint divisibility")
    tree={}
    for i in range(1,len(e)):
        if e[i]==1: continue
        tree[i]=next(j for j in reversed(range(i)) if gcd(a[i,j]//torsions[i],e[i])==1)
    def image(y):
        return tuple((a[i,j]//torsions[i]*y[i]+a[i,j]//torsions[j]*y[j])%m for i,j in edges)
    exact={}
    for y in product(*(range(0,m,m//s) for s in e)):
        key=image(y)
        require(key not in exact,"detector failure")
        exact[key]=y
    accepted=0
    for z in product(range(m),repeat=len(edges)):
        tab=dict(zip(edges,z))
        h=[0]*len(ranks)
        for i,j in tree.items():
            h[i]=pow(a[i,j]//torsions[i],-1,e[i])*(tab[i,j]-a[i,j]//torsions[j]*h[j])%m
        passed=all(x*y%m==0 for x,y in zip(e,h)) and image(h)==z
        require(passed==(z in exact),"image recognition")
        if passed:
            require(exact[z]==tuple(h),"inverse recovery")
            accepted+=1
    return dict(ranks=ranks,torsions=torsions,tested=m**len(edges),valid=accepted)

if __name__=="__main__":
    trials=[(3,1,2),(3,2,2),(3,1,3),(3,2,3),(3,1,4),(5,1,2),(5,1,3)]
    print(json.dumps({"wild_character_shells":[twist_check(*v) for v in trials],
       "scalar_examples":[phase_test([1,2,4,8],[1,1,1,1],[3,6,11,68,94,173]),
          phase_test([1,2,4],[1,2,2],[2,6,12]),
          phase_test([1,3,9],[1,1,1],[7,33,79])]},indent=2))
