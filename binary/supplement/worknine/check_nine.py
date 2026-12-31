"""Swan nine. Binary sums and split digits, standard library only."""
from collections import Counter
from itertools import product
from functools import lru_cache
from fractions import Fraction

def check(test):
    if not test:
        raise ValueError("identity failed")

def g(i):
    return 1 | 1 << i

def times(a,b,n=10):
    v=0
    while b:
        if b & 1:
            v ^= a
        b >>= 1
        a <<= 1
    return v%(1<<n)

@lru_cache(None)
def inv(a):
    check(a & 1)
    b=1
    for i in range(1,10):
        if bit(times(a,b),i):
            b |= 1<<i
    check(times(a,b)==1)
    return b

def bit(a,i):
    return a >> i & 1

def logarithmic(p):
    return times(sum(bit(p,i)<<i for i in (1,3,5,7,9)),inv(p))

def coord(n):
    gs = list(range(1,n+1,2))
    orders = [2**((n//j).bit_length()) for j in gs]
    tab = {}
    for v in product(*(range(order) for order in orders)):
        unit = 1
        for j,count in zip(gs,v):
            for _ in range(count):
                unit = times(unit,g(j),n+1)
        check(unit not in tab)
        tab[unit] = v
    check(set(tab)==set(range(1,1<<(n+1),2)))
    for a,v in tab.items():
        for idx,j in enumerate(gs):
            target = list(v)
            target[idx] = (target[idx]+1)%orders[idx]
            check(tab[times(a,g(j),n+1)]==tuple(target))
    for coeff in product(*(range(i) for i in orders[:-1])):
        powers = [x*(16//d) for x,d in zip(coeff,orders)]+[8]
        yield {a:sum(x*y for x,y in zip(v,powers))%16 for a,v in tab.items()}

def tate(values):
    # Sum in Z[zeta_16] with basis 1,...,zeta_16^7.
    s = [0]*8
    for p,v in values.items():
        k = (v+8*bit(p,9))%16
        s[k%8] += 1 if k<8 else -1
    check(sum(abs(x) for x in s)==32 and max(map(abs,s))==32)
    return next(i+(8 if x<0 else 0) for i,x in enumerate(s) if x)

def families(q,n,j):
    def t(q,n,j):
        if not j:
            return (q-1)*int(n==1)
        d = next((p for p in [2,3] if n%p==j%p==0),1)
        return (q-1)**2*(q**(j-1)-(q**(j//d-1) if d>1 else 0))
    total=0
    for v in range(1,n+1):
        if n%v==j%v==0:
            x=t(q**v,n//v,j//v)
            if v>1:
                x-=t(q**(v//(3 if v==3 else 2)),n//v,j//v)
            check(x%v==0)
            total+=x//v
    return total

def centered(q,r,j):
    check(r in (1,2))
    if r==1:
        return families(q,1,j)
    u2=(families(q*q,1,j//2)-families(q,1,j//2))//2 if j%2==0 else 0
    return 2*families(q,2,j)-u2

def selftwist(q,m,w,d):
    r,f=m//d,d//2
    if m%d or w%f:
        return 0
    count=2*centered(q**f,r,w//f-r)
    if w%d==0:
        count-=centered(q**f,r,w//d)-selftwist(q**f,r,w//d,2)
    check(count>=0 and count%d==0)
    return count//d

def run():
    octics=list(coord(9))
    quartics=list(coord(5))
    check(len(octics)==families(2,8,9)==256)
    check(len(quartics)==families(2,4,5)==16)
    readings=set()
    outcomes=Counter()
    centers=Counter()
    for H in octics:
        A = sum((H[g(9-i)]//8)<<i for i in range(5))
        check(A%2)
        for p in range(1,1024,32):
            check(H[p]==8*bit(times(A,p^1),9))
        w=tate(H)
        check(w==H[A])
        P = A | 128
        def unit(f):
            return (H[f]+8*bit(times(P,logarithmic(f)),9))%16
        for i in range(5,10):
            check(unit(g(i))==8*((i-1)%2)*bit(P,9-i))
        check(unit(P)==H[A])
        def split_fwd(Q):
            R = times(Q,inv(P))
            f = 1 ^ (R<<4 & 1023)
            exponent = sum(bit(Q,4-i)*bit(logarithmic(A),i+1) for i in range(1,5))
            return (unit(f)-8*exponent)%16
        for Q in range(1,16,2):
            check(split_fwd(Q)==H[g(4)])
        readings.add(tuple(H[p] for p in (3,7,11,13)))
        for J in quartics:
            paired={p:(v+J[p%64])%16 for p,v in H.items()}
            corr=(tate(paired)-w-J[A])%16
            check(corr==(H[g(4)]+J[g(4)])%16)
            q1=J[g(4)]//8
            for Q in range(1+2*q1,16,4):
                check(corr==(split_fwd(Q)+8*bit(Q,1))%16)
            outcomes[corr]+=1
        c = bit(A,1)
        corrected = {p:(v+8*c*bit(p,1))%16 for p,v in H.items()}
        check((corrected[A]+8*c)%16==H[A])
        centers[c]+=1
    check(len(readings)==256)
    print("512 units, 256 primitive characters, 4 probes, 256 distinct readings and 2048 centered lifts")
    print("Tate sums of size 512 for all 256 octic labels and 4096 products, with all matching quartic digits")
    print("Quarter-slope correction exponents mod 16",dict(outcomes),"determinant digits",dict(centers))
    check(outcomes=={0:1024,4:1024,8:1024,12:1024})
    for m in range(1,5):
        for w in range(m+1,9*m//4+2):
            if (m,w)==(4,5):continue
            h=Fraction(w,m)-1
            check(h>=Fraction(1,3) and 7*h>1+h and 8*h-1>1+h)
            for i in range(1,m+1):
                check(-(-i*h//1)-Fraction(i,8)>Fraction(9,16))
    residual={ (m,w):families(2,m,w) for m in range(1,5) for w in range(m+1,9*m//4+1)}
    print("Q2 rank Swan total fixed paired-orbits")
    total=0
    for (m,w),size in residual.items():
        n=2*sum(selftwist(2,m,w,d) for d in (2,4))
        check(n%m==0)
        fixed=n//m
        check(fixed<=size and (size-fixed)%2==0)
        print(m,w,size,fixed,(size-fixed)//2)
        total+=fixed
    print("Q2 high window",sum(residual.values()),"fixed",total,"remaining pairs",(sum(residual.values())-total)//2)
    check((sum(residual.values()),total)==(1925,199))
    def pairs(m,w):
        n=2*sum(selftwist(2,m,w,d) for d in (2,4))
        return (residual[m,w]-n//m)//2
    outside=sum(pairs(m,w) for m,w in residual if w!=2*m)
    inner=sum(pairs(m,w) for m,w in residual if w<2*m)
    quadratic=(families(4,2,3)-selftwist(4,2,3,2))//12
    digits=sum((1,1,2,3))
    tests=outside+inner+quadratic+digits
    fixed8=2*4*families(2,4,5)//8
    rows=(len(octics)-fixed8)//2
    check((outside,inner,quadratic,tests,rows)==(177,81,9,274,120))
    print("Intermediate bound after induction and twists",rows,"x",tests,"=",rows*tests)
    @lru_cache(None)
    def substitute(p):
        z=0
        for i in range(9,-1,-1):
            z=times(z,times(2,inv(3)))^bit(p,i)
        return z
    odd=(1,3,5,7,9,11,13,15)
    masks=[g(j) for j in (1,3,5,7,9)]
    allkeys={tuple(H[i] for i in masks):H for H in octics}
    check(len(allkeys)==256)
    orbits=set()
    for key,H in allkeys.items():
        twin=tuple(H[substitute(i)] for i in masks)
        for i in range(1,1024,2):
            check(substitute(substitute(i))==i)
            check(allkeys[twin][i]==H[substitute(i)])
        if key!=twin:
            orbit=frozenset(tuple(x*b%16 for x in k) for k in (key,twin) for b in odd)
            check(orbit<=allkeys.keys())
            orbits.add(orbit)
    check(len(set().union(*orbits))==sum(map(len,orbits))==240)
    check(Counter(map(len,orbits))=={2:8,4:12,8:6,16:8})
    common_bound=4*(12//4)
    free_bound=(144-(3*36-2*common_bound))//12
    final=outside+inner+digits+free_bound
    check(len(orbits)*final==9180)
    print("Orbit sizes",sorted(Counter(map(len,orbits)).items()))
    print("Sufficient sign bound",len(orbits),"x",final,"=",len(orbits)*final)

if __name__ == "__main__":
    run()

