"""Tate sums for the 22 induced families with a quartic drop."""
from induced import F,sign,tr,mul,norms,ROOT
import csv
from collections import Counter
from itertools import product


def half_sum(exps):
    """All summands are fourth roots. Work in the Gaussian integers."""
    vals = Counter(k % 48 for k in exps)
    assert set(vals) <= {0,12,24,36}
    return {(2,0):0,(0,2):12,(-2,0):24,(0,-2):36}[
        (vals[0]-vals[24],vals[12]-vals[36])]


def records():
    for a,i,j,tau in product(F,(0,1),(0,1),(0,8,16)):
        def res(x):
            return tau*(x-1) % 24
        x,y=sign(a)//2+12*i, sign(mul(a,2,2))//2+12*j
        L=(0,x,y,(x+y+sign(mul(a,2)))%24)
        if (a,L,tau) >= (mul(a,a),tuple(L[mul(z,z)] for z in F),-tau %24):
            continue
        def phi(d,b,eta):
            return tuple((L[z]+eta*tr(z)+12*(b*norms(z)+d*tr(z)))%24 for z in F)
        I=-L[a]%24
        U=-L[1]%24
        D=sign(a)
        values=[I,U,D]
        for v in (6,18):
            values.append((-phi(0,1,v+12)[a^1]-I)%24)
        for b,s,wy in ((0,0,0),(0,12,0),(1,6,-3),(1,18,3)):
            lam=phi(1,b,s+12*(1+b))
            if m:=a^b:
                k=4
                W=24-2*res(m)+half_sum(-2*r for r in lam)
            elif any(lam):
                k=2
                d,=[d for d in (1,2,3) if all(lam[z]==sign(mul(d,z)) for z in F)]
                W=-2*res(d)
            else:
                k=0
                assert tau
                W=24
            values.extend((18+k,(W+(6-k)*wy)%48))
        yield tuple(values)


def archived():
    with (ROOT / "swan-six-comparison.csv").open(encoding='utf-8',newline='') as f:
        lookup={}
        for r in csv.DictReader(f):
            if r['torsion']=='2' and r['pair_swan']!='24':
                assert r['arithmetic_48']==r['split_48']
                lookup[r['coordinate'],r['quartic']]=(int(r['pair_swan']),int(r['split_48']))
    with (ROOT / "swan-six-unequal.csv").open(encoding='utf-8',newline='') as f:
        for r in csv.DictReader(f):
            if r['torsion']=='2' and r['sw_R0']!='24':
                yield (int(r['I_24']),int(r['line_24']),12*int(r['alpha']),
                       int(r['cubic_i_24']),int(r['cubic_minus_i_24']),
                       *(n for j in ('R0','R1','Cplus','Cminus') for n in lookup[r['coordinate'],j]))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    a=Counter(records())
    assert len(a) == sum(a.values()) == 22 and a == Counter(archived())
    print("22 induced contact records, 88 quartic comparisons, exact Gaussian sums.")
