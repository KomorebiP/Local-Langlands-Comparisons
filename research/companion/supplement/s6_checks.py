"""GL(8), Swan six. Enumerate the arithmetic rows and compare the split conductor multiset."""
from collections import Counter
from itertools import product
from fractions import Fraction as Q
from pathlib import Path
import argparse, csv, io, json, hashlib
import s6_standard


def check(condition, what):
    if not condition:
        raise ArithmeticError(what)


def mul(a,b):
    z=(a if b&1 else 0)^((a<<1) if b&2 else 0)
    return z^7 if z&4 else z


def sq(a):
    return mul(a,a)


def trace(a):
    return a^sq(a)


def conjugate(A):
    # Powers of i on 1+u,1+c u. The cross term from c^2=1+c has sign Tr(hc).
    if A[0]=='R':
        _,r,e,j=A
        return ('R',sq(r),sq(e),2*j%3)
    _,k,h,p,l,j=A
    return ('K',sq(k),sq(h),p,(p+l+2*trace(mul(h,2)))%4,2*j%3)


def quartics():
    ans=set()
    for r,e,j in product(range(1,4),range(4),range(3)):
        ans.add(('R',r,e,j))
    for k,h,p,l,j in product(range(1,4),range(1,4),range(4),range(4),range(3)):
        if p%2==trace(h) and l%2==trace(mul(h,sq(2))):
            ans.add(('K',k,h,p,l,j))
    check(len(ans)==144,'quartic count')
    for A in ans:
        check(conjugate(A) in ans and conjugate(conjugate(A))==A,'Frobenius')
    return ans


def matches(A):
    return A[1]==1 if A[0]=='R' else A[1]==A[2]


def fourth(A):
    # Exponent on zeta_12 of the centered standard fourth power.
    log={1:0,2:1,3:2}
    if A[0]=='R':
        _,r,e,j=A
        return (4*j*log[r])%12
    _,k,h,p,l,j=A
    unit={1:p,2:l,3:(p+l+2*trace(mul(h,2)))%4}[k]
    return (9*unit+4*j*(log[k]-log[h]))%12


def torsion_two():
    S=quartics()
    fixed=sorted(A for A in S if A==conjugate(A))
    check(fixed==[('K',1,1,2,1,0),('K',1,1,2,3,0),('R',1,0,0),('R',1,1,0)],'fixed entries')
    check(sum(map(matches,S))==48,'binary label')
    for A in sorted(S):
        if A>=conjugate(A):
            continue
        if not matches(A):
            v=[12]*4
        elif A[0]=='R':
            v=[9+int(A[2]!=i) for i in (0,1)]+[11,11]
        elif A[1]!=1:
            v=[11]*4
        else:
            # The norm gives (2,3) for beta+ and (2,1) for beta- over F4.
            v=[11,11]+[9+int((A[3],A[4])!=(2,(-e)%4)) for e in (3,1)]
        check(fourth(A)==fourth(conjugate(A)),'standard invariant under Frobenius')
        yield '.'.join(map(str,A)),tuple(2*x for x in v),fourth(A)


def torsion_one():
    yield 'R0.D',(19,20,22,22),0
    yield 'R1.D',(20,19,22,22),0
    yield 'L.D',(22,22,20,19),12
    yield 'L.Dchi',(22,22,19,20),12
    for lab in ('I0','I4','J2','J6'):
        yield 'L.'+lab,(22,22,21,21),12 if lab.startswith('I') else 0
    for g,i,j,w,z in s6_standard.octics():
        if g==3:
            yield f'L3.{i}',(21,21,22,22),3*z
        else:
            yield f'L1.{i}.{j}',(23,)*4,3*z


def split_one():
    out=Counter()
    for r,a,b,c,e in s6_standard.run()[0]:
        if r==1:
            for i in range(2*a,2*a+2):
                v=tuple(19 if j==i else 20 if j//2==a else 22 for j in range(4))
                out[v,12*e]+=1
        if r==3:
            v=tuple(21 if j//2==a else 22 for j in range(4))
            out[v,12*e]+=2
        if r==5:
            for m in range(4):
                out[(23,)*4,3*e+6*m]+=1
    return out


def matrix():
    # Index the four test slots by their dual endo-classes.
    out=Counter()
    def add(t, d, n):
        out[t,tuple(18+8*x for x in d)]+=n
    for i in range(4):
        dist=[0 if i==j else Q(1,4) if i//2==j//2 else Q(1,2) for j in range(4)]
        add(2,dist,1)
        add(1,[max(Q(1,8),x) for x in dist],1)
    for b in range(2):
        add(2,[Q(1,4) if j//2==b else Q(1,2) for j in range(4)],3)
        add(1,[Q(3,8) if j//2==b else Q(1,2) for j in range(4)],4)
    add(1,[Q(5,8)]*4,16)
    add(2,[Q(1,2)]*4,12)
    add(2,[Q(3,4)]*4,48)
    return out


def split_fourth():
    # Repeated, nonfixed binary, and nonbinary second-symbol rows.
    out=Counter()
    for i in range(4):
        v=tuple(18 if i==j else 20 if i//2==j//2 else 22 for j in range(4))
        out[v,6*(i//2)]+=1
    for b in range(2):
        v=tuple(20 if j//2==b else 22 for j in range(4))
        out[v,0]+=3
    for c,a in product((1,2),range(4)):
        if c==1 and a<2:
            continue
        if c==1 and a==3:
            continue # choose a=2 from its two-element orbit
        v=(22 if c==1 else 24,)*4
        z=3*trace(c) if a else 0
        signs=[z,z,(z+6)%12,(z+6)%12] if a else [0]*4
        for s,j in product(signs,range(3)):
            out[v,(s+4*j*(c!=1))%12]+=1
    return out


def symbols():
    # Degree-k symbol A = (k,mask) sends e_i to mask[i] e_{i+k}.
    def compose(x,y):
        m,a=x
        n,b=y
        return m+n,sum(((a>>((i+n)%8))&(b>>i)&1)<<i for i in range(8))
    def powers(n):
        return -6*n,255
    def sums(mask):
        return tuple((mask&v).bit_count()%2 for v in (85,170))
    for r in (1,3,5):
        q=0
        for i in range(4):
            d,c=compose(powers(i),compose((-r,3),powers(3-i)))
            q^=c
        check(q==255 and d==-18-r,'critical symbol')
        for m in range(256):
            x=(r,m)
            y=powers(1)
            z=compose(x,y)[1]^compose(y,x)[1]
            check(sums(z)==(0,0) and ((z==0)==(m in (0,85,170,255))),'parity kernel')
        for m,j in product((0,85,170,255),(1,2)):
            x=(j,m)
            y=(-r,3)
            z=compose(x,y)[1]^compose(y,x)[1]
            check(sums(z)==(int(m in (85,170)),)*2,'two-sum comparison')


def run():
    if not __debug__:
        raise RuntimeError('Run without optimization to enable the finite checks')
    symbols()
    rows=[]
    counts=Counter()
    phases=Counter()
    one=Counter()
    for t,f in enumerate((torsion_one,torsion_two),1):
        for name,v,standard in f():
            counts[t,v]+=1
            z=standard if t==1 else 2*standard
            rows.append([t,name,8//t,*v,z])
            if t==2:
                phases[v,standard]+=1
            else:
                one[v,z]+=1
    check(counts==matrix(),'ordered conductor multisets')
    check(phases==split_fourth() and sum(phases.values())==70,'ordered standard refinement')
    check(one==split_one() and sum(one.values())==28,'torsion one refinement')
    check(len({(t,n) for t,n,*_ in rows})==98,'family labels')
    check(all(any(x%2 for x in v) for t,v in counts if t==1),'torsion-one orientation')
    stream=io.StringIO(newline='')
    writer=csv.writer(stream,lineterminator='\n')
    writer.writerow(['torsion','arithmetic_family','lifts','sw_R0','sw_R1','sw_Cplus','sw_Cminus','W4_24'])
    writer.writerows(rows)
    blob=stream.getvalue().encode('ascii')
    return blob,dict(families=len(rows),lifts=sum(r[2] for r in rows),profiles=len(counts),
                     strict_drop=sum(int(max(r[3:7])<24) for r in rows),
                     strict_lifts=sum(r[2] for r in rows if max(r[3:7])<24),
                     t1_standard_keys=len(one),t2_standard_keys=len(phases),
                     refined_classes=len(one)+len(phases),largest_group=max([*one.values(),*phases.values()]),
                     sha256=hashlib.sha256(blob).hexdigest())


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--csv',action='store_true')
    args=ap.parse_args()
    blob,stats=run()
    path=Path(__file__).with_name('swan-six-conductors.csv')
    if args.csv:
        path.write_bytes(blob)
    check(path.read_bytes()==blob,'index replay')
    print(json.dumps(stats,indent=2))
