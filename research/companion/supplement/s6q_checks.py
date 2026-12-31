"""Check the Swan-six induced-family comparison. Use Python with assertions enabled."""
import argparse
from collections import Counter, defaultdict
from itertools import product, combinations
import s6q_decode
from pathlib import Path
import csv, io
import S6q_matrix, S6q_mixed, S6q_mixdrop, S6q_monomials, S6q_monodrop
from s6_checks import mul, sq, trace, conjugate, torsion_two

tests = ('R0', 'R1', 'Cplus', 'Cminus')
# All scalar phases below are exponents modulo 24, unless marked as Gaussian integers.
def sign(x):
    return 12 * trace(x)

def labels(A):
    if A[0]=='R':
        _,r,e,tau=A
        c=sq(r)
        ell=tuple(sign(mul(mul(c,e),x)) for x in range(4))
        return c,0,ell,tau
    _,a,h,p,l,tau=A
    return mul(h,sq(a)),a,tuple(6*v for v in S6q_matrix.unit_char(a,mul(h,sq(a)),p,l)),tau

def twist(tau,x):
    assert x in (1,2,3)
    return 8*tau*(x-1)

def data(index):
    # (test bit, dual first unit, exponent of W(Y)^2)
    return int(index>=2),(0,12,18,6)[index],(0,0,-3,3)[index]

def discrepancy(ell,b,m):
    z, = [d for d in range(4) if all(
        (ell[x]-m*trace(x)-12*b*(x!=0)-sign(mul(d,x)))%24==0
        for x in range(4))]
    return z

def arithmetic(A,index,drop):
    c,a,L,tau=labels(A)
    b,m,w2=data(index)
    p=(-m)%24
    if c!=1:
        r=twist(tau,c)
        if not a:
            return 24,r+(0 if not b else 12+m+sign(A[2]))
        if not b:
            return 24,r-L[mul(sq(c),a)]+index*sign(mul(c,a))
        return 24,r+{1:0,c:12-L[c],sq(c):p-L[1]}[a]
    if not a and not b:
        z=A[2]^index
        return (20,twist(tau,sq(z))) if z else (18,12)
    if a and b:
        if a!=1:
            return 22,w2+twist(tau,a)+(L[1] if (L[1]-p-L[a])%24==0 else 12)
        z, = [d for d in range(4) if all(
            (L[x]+p*trace(x)+12*(x!=0)-sign(mul(d,x)))%24==0
            for x in range(4))]
        return (20,-p-twist(tau,z)) if z else (18,p+w2)
    if a:
        power,weight,_=drop[index,a,A[3],A[4]]
        return 22,12+6*power+twist(tau,weight)
    power,weight,_=drop[A[2],1,2,m//6]
    assert weight==1
    return 22,6*power-3*w2

def gaussian(exp):
    assert exp%6==0
    return ((1,0),(0,1),(-1,0),(0,-1))[(exp//6)%4]

def phase_ratio(x,y):
    # (-1+i^x)/(1+i^y) by multiplication with conjugate.
    u,v=gaussian(x)
    r,s=gaussian(y)
    assert u==r==0
    return 6*((1,0),(0,1),(-1,0),(0,-1)).index(
        ((v*s-1)//2,(s+v)//2))

def split(A,index):
    c,a,L,tau=labels(A)
    b,m,w2=data(index)
    if c!=1:
        z=a^b
        val=twist(tau,c)-L[mul(sq(c),z)]+m*trace(mul(c,z))+12*b*(a!=b)
        return 'leading',24,val
    if a>1:
        h=a^b
        z=sq(h)
        gamma=12*(1+b)+m+L[z]+sign(mul(sq(a),z))
        ratio=phase_ratio(12*b+L[1],gamma)
        second=mul(sq(a),h)^mul(mul(a,1-b),z)
        return 'nonbinary',22,-twist(tau,h)-L[h]+sign(second)+m+w2+ratio
    fixed=(L[1]==12*a)
    if fixed:
        assert tau!=0
        # Recover ordinary binary first value of U and W(U)^2 from its restriction.
        s=(L[2]-12*a)%24
        assert s in ((0,12) if not a else (6,18))
        u2=0 if not a else (-3 if s==6 else 3)
        for x in range(4):
            assert (s*trace(x)+12*a*(x!=0)-L[x])%24==0
        if a==b:
            if s==m:
                return 'repeated',18,12-3*u2
            return 'repeated',20,12*a-2*u2
        return 'repeated',22,(m-u2 if a else s-w2)-u2
    if a==b:
        d=discrepancy(L,b,m)
        assert d>=2
        return 'exchanged-same',20,2*w2-twist(tau,d)
    possible=[]
    for s in (6*a,6*a+12):
        d=discrepancy(L,a,s)
        assert d>=2
        z=d^1
        # Forward unit by transfer, including the two perturbation signs.
        q=-s*trace(z)+12*a*int(bool(z))+sign(a)+2*sign(mul(d,z))
        assert (q-s)%24==0
        repeated=m+s if a else s-w2
        possible.append((repeated+2*s-q+m-12*b)%24)
    assert len(set(possible))==1
    return 'exchanged-opposite',22,possible[0]

def symbols():
    # M_2(F2) as row-major bit strings. Verify the full commutator and trace tests.
    mats=tuple(product(range(2),repeat=4))
    def add(*ms):
        return tuple(sum(col)%2 for col in zip(*ms))
    def prod(x,y):
        return tuple((x[2*i]*y[j]+x[2*i+1]*y[2+j])%2 for i,j in product(range(2),repeat=2))
    A=(0,1,1,1)
    Z=prod(A,A)
    I=(1,0,0,1)
    O=(0,0,0,0)
    E=(0,1,0,0)
    def tr(x):
        return x[0]^x[3]
    def form(x,y):
        return tr(prod(A,add(prod(x,y),prod(y,x))))
    assert {x for x in mats if all(form(x,y)==0 for y in mats)}=={O,I,A,Z}
    f=prod(prod(A,E),Z)
    g=prod(prod(Z,E),A)
    assert form(E,f)==form(E,g)==form(f,g)==1
    assert add(E,f,g)==I and add(prod(E,f),prod(E,g),prod(f,g))==A
    assert tr(prod(Z,I))==tr(prod(Z,E))==tr(prod(Z,Z))==1
    assert {M for M in mats if M[1]==M[3]==0 and not form(E,M)}=={O,add(Z,E)}
    assert tr(prod(A,prod(add(Z,E),Z)))^tr(prod(A,prod(Z,E)))^tr(prod(A,prod(E,Z)))==1
    for a in (0,1,2,3):
        assert S6q_matrix.coeffs(a,1)==[1^mul(sq(a),a),sq(a),a,1]


def read(name):
    with Path(name).open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))

def assemble(drop):
    old=read('swan-six-unequal.csv')
    targets=read('swan-six-targets.csv')
    assert len(old)==98 and len(targets)==392
    families={r['coordinate']:r for r in old}
    cols={(r['coordinate'],r['quartic']):r for r in targets}
    assert len(cols)==392
    answers={}
    counts=Counter()
    buckets=defaultdict(list)
    swans=Counter()
    for name,vec,I in torsion_two():
        row=families[name]
        assert row['torsion']=='2' and row['lifts']=='4' and int(row['I_24'])==2*I
        parts=name.split('.')
        A=(parts[0],*map(int,parts[1:]))
        v=[]
        for j,test in enumerate(tests):
            route,sw,y=split(A,j)
            sw1,x=arithmetic(A,j,drop)
            assert sw1==sw==vec[j]==int(row['sw_'+test])
            assert x%24==y%24,(A,j,route,x%24,y%24)
            k=(24-sw)//2
            assert (sw-6*k)%8==0
            t=cols[name,test]
            assert t['power']=='1' and t['divide_by_quartic']==''
            assert t['group']==row['group'] and int(t['divide_by_standard_power'])==k
            mate=conjugate(A)
            r2,s2,y2=split(mate,j)
            s3,x2=arithmetic(mate,j,drop)
            assert route==r2 and sw==s2==s3 and x%24==x2%24==y2%24
            v.append(x%24)
            answers[name,test]=(route,sw,x%24,y%24)
            counts[route]+=1
            swans[sw]+=1
        buckets[row['group']].append(tuple(v))
    assert len(answers)==280 and len(buckets)==58
    assert counts=={'leading':192,'repeated':16,'nonbinary':48,
                    'exchanged-same':12,'exchanged-opposite':12}
    assert Counter(map(len,buckets.values()))=={1:52,3:6}
    assert all(len(v)==len(set(v)) for v in buckets.values())
    print('Matched torsion-two comparisons by calculation:',sorted(counts.items()))
    print('By pair Swan:',sorted(swans.items()))
    print('All Frobenius mates agree. The six tied triples separate.')
    print('70/70 induced families, 280/392 normalized expressions. 112 torsion-one expressions open.')
    lines=io.StringIO(newline='')
    writer=csv.writer(lines,lineterminator='\n')
    writer.writerow([*targets[0],'torsion','pair_swan','calculation','arithmetic_24','split_24','status'])
    for t in targets:
        name,test=t['coordinate'],t['quartic']
        fam=families[name]
        if fam['torsion']=='1':
            assert (name,test) not in answers
            writer.writerow([*t.values(),1,fam['sw_'+test],'','','','open'])
        else:
            route,sw,x,y=answers[name,test]
            writer.writerow([*t.values(),2,sw,route,x,y,'formulas_agree'])
    return lines.getvalue().encode('utf8')

def probe_checks():
    rows=[r for r in read('swan-six-unequal.csv') if r['torsion']=='2']
    eq={(r['coordinate'],r['quartic']):int(r['split_24']) for r in read('swan-six-equal.csv')
        if r['torsion']=='2'}
    samples=[]
    for r in rows:
        i,al,v,w,l,b,c=[int(r[k]) for k in
                         ('I_24','alpha','cubic_i_24','cubic_minus_i_24','line_24','B','C')]
        bits=[(1,0,1)]+[h for h in product(range(2),repeat=3) if h!=(1,0,1)]
        upper=tuple((l*d+12*(b*f+c*(p+d)))%24 for d,f,p in bits)
        k=(i,)+tuple(int(r['sw_'+y]) for y in tests)
        values=tuple(eq[r['coordinate'],y] for y in tests)+(12*al,v,w)+upper
        samples.append((k,values))
    def size(J):
        return len({(k,tuple(v[j] for j in J)) for k,v in samples})
    bounds=[max(size(J) for J in combinations(range(15),n)) for n in range(5)]
    assert bounds==[17,44,59,67,70]
    assert [size(J) for J in ((),(2,),(2,7),(0,2,7),(0,2,4,7))]==bounds
    assert size(range(4))==64
    assert [size(tuple(range(4,15))+(j,)) for j in range(4)]==[68]*4
    assert all(size(tuple(range(4,15))+J)==68 for J in ((0,1),(2,3)))
    # Even the starting data don't make a single adaptive choice sufficient.
    blocks=defaultdict(list)
    for k,v in samples:
        blocks[k].append(v)
    assert any(max(len({v[j] for v in vs}) for j in range(15))<len(vs)
               for vs in blocks.values())
    print('Best fixed probe counts with I and all four conductors:',bounds)
    print('All four quartics alone: 64. All unequal plus either quartic group: 68.')
    ar=s6q_decode.library('arithmetic')
    sp=s6q_decode.library('split')
    assert ar==sp and len(ar)==280
    for src,dst in ((ar,sp),(sp,ar)):
        paths=Counter()
        for (name,w),record in src.items():
            answers=[]
            for n in range(3):
                got=s6q_decode.decode(dst,w,answers)
                if 'coordinate' in got:
                    assert (got['coordinate'],got['W_96'])==(name,w)
                    paths[tuple(got['tests'])]+=1
                    break
                answers.append(record[got['next']])
            else:
                raise AssertionError('three probes needed')
        assert paths=={('D','line'):96,('D','R0'):48,('Cplus',):64,
                       ('Cplus','line'):48,('Cplus','R0'):24}
    print('Both lookup directions: 64 classes in one probe, 216 in two, given W.')

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Checks require enabled assertions.')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--csv',action='store_true',help='write output table instead of comparing it')
    opt=parser.parse_args()
    symbols()
    print('Verified binary commutator and residue symbols, including quartic coefficients.')
    S6q_matrix.verify()
    S6q_monomials.main()
    S6q_monodrop.main()
    S6q_mixed.run()
    print('64 mixed evaluations, both inducing character choices.')
    drop=S6q_mixdrop.run_drop()
    print(len(drop),'mixed drop comparisons, both tower choices.')
    result=assemble(drop)
    path=Path('swan-six-equal.csv')
    if opt.csv:
        path.write_bytes(result)
    else:
        assert path.read_bytes()==result
    probe_checks()
