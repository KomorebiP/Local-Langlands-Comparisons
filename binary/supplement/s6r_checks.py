"""Swan six over a binary residue field. Exact phase comparison and reconstruction."""
import argparse
import csv
import io
from collections import Counter, defaultdict
from itertools import product, permutations, combinations
from pathlib import Path

import S6r_five as five
import S6r_octic as octic
import S6r_quadratics as quadratic
import s6_standard
from s6_checks import torsion_one
from s6q_checks import tests, read

# Normalized answers on zeta_48, ordered R0 R1 C+ C-.
def index_one(name,side):
    # Splitting uses the two reference squares in S6q-repeated with alpha=1.
    a=int(name.startswith('L.'))
    e=int(name in ('R1.D','L.Dchi'))
    s=24*e if not a else 12*(-1)**e
    u2=0 if not a else -6*(-1)**e
    ans=[]
    for i in range(4):
        b=int(i>=2)
        test2=-6*(-1)**i if b else 0
        m=24*i if not b else -12*(-1)**i
        if side=='split':
            if a==b:
                ans.append(test2 if (s-m)%48==0 else 24+24*a-2*u2)
            else:
                ans.append((m-u2 if a else s-test2)-u2)
        elif not a:
            ans.append((0 if i==e else 24) if not b else 24*(1+e)+11*test2)
        elif not b:
            ans.append(24*(1+i)-s) # mixed raw square divided by beta standard
        elif i-2==e:
            ans.append(24+24+10*test2-2*s)
        else:
            ans.append(19*test2-s)
    return tuple(x%48 for x in ans)

def split_three(name):
    if name.startswith('L3'):
        j=int(name[-1])
        a,b,s=0,j%2,0
        L=12*j*(-1)**b
        u,v=0,0
    else:
        a,b,s=1,int(name[2]=='I'),-12
        L=12 if name[-1] in '02' else -12
        u,v=-3,3
    I=24*(1+a+a*b)%48
    assert (2*L-24*a*(1-b)+I*b)%48==0
    same=(6*u-b*L,3*(v-u)+(2*b-1)*L+(1-b)*s)
    if a:
        opposite=tuple(-L+24*i*(1-b)+24*i+s for i in range(2))
        return L%48,tuple(x%48 for x in opposite+same)
    opposite=tuple(-L-12*p*(1-b)+6*p for p in (1,-1))
    return L%48,tuple(x%48 for x in same+opposite)

def split_five(j,l):
    b=j%2
    c=b^l
    I=18*j
    r=(I*(b+2*c),24*c)
    m=tuple(-3*p-12*p*(1^b^c)+I*(1-2*b)+24*b*c for p in (1,-1))
    return tuple(x%48 for x in r+m)

def arithmetic_octic(g,j,l,standard):
    # Reconstruct the raw root on both slots by the actual finite sums.
    # Exponents here use zeta_192. The eight centered shifts are checked separately.
    R=[octic.primitive(j,l,e,g) for e in (0,1)]
    C=[octic.mono(j,l,2*p%8,g) for p in (1,-1)]
    ans=set()
    for z in range(3*j if g==1 else 12,192,24):
        w=standard*24+6*z
        p,q=[24*r+(23 if g==1 else 21)*z for r in R]
        a,b=[24*r+(23 if g==1 else 22)*(z-12*sign) for r,sign in zip(C,(1,-1))]
        t=(2*p-w,q-p,a-p,b-p) if g==1 else (2*p-3*w,q-p,a-w,b-w)
        assert all(k%4==0 for k in t)
        ans.add(tuple(k//4%48 for k in t))
    value,=ans
    return value

def check_det(a,b):
    entries={}
    for d,mask in ((-6,255),(-4,3*a),(-3,3),(-2,b),(0,255)):
        for j in range(8):
            if mask>>j&1:
                entries[(j+d)%8,j]=((j+d)//8,int(d==0))
    coeff=Counter()
    for perm in permutations(range(8)):
        if not all((perm[j],j) in entries for j in range(8)):
            continue
        u,v=map(sum,zip(*(entries[perm[j],j] for j in range(8))))
        odd=sum(perm[i]>perm[j] for i,j in combinations(range(8),2))
        coeff[6+u,v]+=(-1)**(odd+8-v)
    Z={(3,4):1,(1,1):-a,(0,0):-1}
    expected=Counter({(3,3):-1})
    for (i,j),p in Z.items():
        for (k,l),q in Z.items():
            expected[i+k,j+l]+=p*q
        expected[2+i,2+j]-=b*p
    assert coeff==expected
    # Laurent polynomials in t for Newton sums
    co=[Counter() for _ in range(9)]
    for (i,j),p in coeff.items():
        co[8-j][i-6]=p
    tr=[{}]
    for j in range(1,7):
        t=Counter({i:-j*p for i,p in co[j].items()})
        for k in range(1,j):
            for i,p in co[k].items():
                for l,q in tr[j-k].items():
                    t[i+l]-=p*q
        tr.append(t)
    def scaled(n,k):
        assert all(i>=-k or p==0 for i,p in tr[n].items())
        return tr[n][-k]%2
    assert scaled(2,1)==scaled(3,2)==scaled(6,4)==0 and scaled(5,3)==(1^a*b)

def new_entries():
    five.masks()
    for a,b in product(range(2),repeat=2):
        five.check_polynomial(a,b)
        five.units(a,b)
        check_det(a,b)
    print('Both critical-index determinants, index-three Newton residues and marked lines checked.')
    octic.check()
    raw={(g,j,l):v for g,j,l,v,_ in s6_standard.octics()}
    assert len(raw)==20
    for (g,j,l),v in raw.items():
        assert octic.tate(octic.primary(j,l,g),octic.inv(1^(1<<g),7-g),g-1)==v
    print('All 20 raw octic standards agree with the previous executable calculation.')
    quad={}
    for k,entries in quadratic.rows().items():
        (d,S,A,r0,r1),=entries
        I=k.startswith('I')
        quad['L.'+k]=(2*r0,2*r1,(4*I+3+2*S-6*A)%8,(5+(4*d if I else 4+2*S))%8)
    assert quad=={'L.I0':(4,0,3,5),'L.I4':(0,4,7,1),'L.J2':(4,4,5,7),'L.J6':(0,0,5,3)}
    print('Verified 16 quartic induction entries from the rank-two line sums.')
    for name,vec,I in torsion_one():
        if name.startswith('L1.'):
            g,j,l=1,*map(int,name.split('.')[1:])
            a=arithmetic_octic(g,j,l,raw[g,j,l])
            y=split_five(j,l)
            label=f'b={j%2} c={l^(j%2)} I48={2*I}'
            r=5
        elif name.startswith('L3.'):
            j=int(name[-1])
            a=arithmetic_octic(3,j,0,raw[3,j,0])
            L,y=split_three(name)
            label=f'a=0 b={j%2} L48={L}'
            r=3
        elif name in quad:
            a=tuple(6*k for k in quad[name])
            L,y=split_three(name)
            label=f'a=1 b={int(name[2]=="I")} L48={L}'
            r=3
        else:
            a=index_one(name,'arithmetic')
            y=index_one(name,'split')
            label='nearest='+tests[vec.index(19)]
            r=1
        assert a==y,(name,a,y)
        yield name,(r,label,vec,I,a,y)

def merged():
    eq=read('swan-six-equal.csv')
    old=read('swan-six-unequal.csv')
    extra=dict(new_entries())
    assert len(extra)==28
    bygroup=defaultdict(set)
    out=[]
    for row in old:
        name=row['coordinate']
        t=int(row['torsion'])
        v=tuple(int(row['sw_'+y]) for y in tests)
        terms=eq[len(out):len(out)+4]
        if t==1:
            r,label,vec,I,ar,sp=extra[name]
            assert (v,int(row['I_24']))==(vec,I)
            calc='index-'+str(r)
        else:
            label='interior='+name
            ar=tuple(2*int(e['arithmetic_24']) for e in terms)
            sp=tuple(2*int(e['split_24']) for e in terms)
        assert ar==sp and ar not in bygroup[row['group']]
        bygroup[row['group']].add(ar)
        for j,e in enumerate(terms):
            assert e['coordinate']==name and e['quartic']==tests[j] and int(e['pair_swan'])==v[j]
            assert (e['status']=='open')==(t==1)
            d={k:e[k] for k in list(e)[:8]}
            d.update(calculation=calc if t==1 else e['calculation'],split_label=label,
                     arithmetic_48=ar[j],split_48=sp[j])
            out.append(d)
    assert len(out)==392 and len(bygroup)==82 and sum(map(len,bygroup.values()))==98
    print('All 112 torsion-one entries agree. The 392 expressions separate all 98 families inside their groups.')
    return old,out

def as_csv(rows):
    buf=io.StringIO(newline='')
    writer=csv.DictWriter(buf,fieldnames=list(rows[0]),lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    return buf.getvalue().encode('utf8')


def expand(old,data,side):
    # Actual roots in exponents on zeta_192. The pivot sign names a lift,
    # and does not prescribe a choice of reference extension on either side.
    for k,row in enumerate(old):
        name=row['coordinate']
        t=int(row['torsion'])
        sw=tuple(int(row['sw_'+y]) for y in tests)
        terms=data[4*k:4*k+4]
        pivot=next((j for j,s in enumerate(sw) if s%2),None)
        assert (t==2)==(pivot is None)
        flags=range(2) if t==1 else range(1)
        lifts=set()
        for w in range(2*int(row['I_24']),192,48):
            for sign in flags:
                p=[None]*4
                for j,e in enumerate(terms):
                    d=int(e['divide_by_standard_power'])
                    z=(4*int(e[side+'_48'])+d*w)%192
                    if j==pivot:
                        assert e['power']=='2' and not e['divide_by_quartic'] and z%2==0
                        p[j]=z//2+96*sign
                    else:
                        assert e['power']=='1'
                        if e['divide_by_quartic']:
                            assert e['divide_by_quartic']==tests[pivot] and p[pivot]!=None
                            z+=p[pivot]
                        p[j]=z%192
                lifts.add((w,*p))
                record=dict(coordinate=name,torsion=t,split_label=terms[0]['split_label'],
                            W_192=w,pivot=tests[pivot] if t==1 else '',pivot_sign=sign if t==1 else '')
                for j,y in enumerate(tests):
                    record['sw_'+y]=sw[j]
                    record[y+'_192']=p[j]
                record['D_192']=(2*w+96*int(row['alpha']))%192
                record['line_192']=8*int(row['line_24'])
                for label in ('cubic_i','cubic_minus_i'):
                    record[label+'_192']=(3*w+8*int(row[label+'_24']))%192
                yield record
        w0,*p0=min(lifts)
        orbit={((w0+6*d)%192,*((p+d*s)%192 for p,s in zip(p0,sw))) for d in range(0,192,24)}
        assert len(lifts)==8//t and lifts==orbit

def probes(old,lifts):
    bits=[(1,0,1)]+[r for r in product(range(2),repeat=3) if r!=(1,0,1)]
    byname={r['coordinate']:r for r in old}
    for row in lifts:
        base=byname[row['coordinate']]
        w=row['W_192']
        alpha=96*int(base['alpha'])
        line,b,c=(int(base[s]) for s in ('line_24','B','C'))
        upper=tuple((8*line*d+96*(b*f+c*(p+d)))%192 for d,f,p in bits)
        v=tuple((row['sw_'+j],row[j+'_192']) for j in tests)
        v+=(w,2*w%192,3*w%192,4*w%192,(2*w+alpha)%192,(4*w+alpha)%192)
        v+=(row['cubic_i_192'],row['cubic_minus_i_192'])+upper
        yield v


def reconstruction(old,lifts):
    from s6r_decode import identify,probe,load_rows
    cols=list(probes(old,lifts))
    def size(J):
        return len({tuple(v[j] for j in J) for v in cols})
    # All four are forced by the unique odd test in each index-one family.
    assert [size([j for j in range(20) if j!=i]) for i in range(4)]==[500]*4
    assert size([0,1,2,3,4,12])==504
    bounds=[]
    for n in range(1,6):
        best=max(size(J) for J in combinations(range(20),n))
        bounds.append(best)
    assert bounds==[133,324,448,484,500]
    assert [size(J) for J in [(2,),(2,11),(0,2,4),(0,2,4,12),(0,1,2,4,12)]]==bounds
    print('Best fixed probe counts at budgets one to six:',bounds+[504])
    # One selected bad fiber for every first choice suffices to disprove depth two.
    for j in range(20):
        fibers=defaultdict(list)
        for v in cols:
            fibers[v[j]].append(v)
        assert any(all(len({v[i] for v in group})<len(group) for i in range(20))
                   for group in fibers.values())
    paths=Counter()
    loaded=load_rows()
    for row in lifts:
        w=row['W_192']
        answers=[]
        for n in range(3):
            got=identify(loaded,w,answers)
            if 'match' in got:
                assert all(str(v)==str(got['match'][k]) for k,v in row.items())
                paths[tuple(got['tests'])]+=1
                break
            answers.append(probe(row,got['next']))
        else:
            raise AssertionError('Depth three failed.')
    assert sum(paths.values())==504 and sum(v for k,v in paths.items() if len(k)==1)==172
    print('Adaptive lookup including W: 172 in two, 332 in three. Two never suffice uniformly.')
    print('Additional test paths:',sorted(paths.items()))

def run(write):
    if not __debug__:
        raise RuntimeError('Assertions must be enabled.')
    old,data=merged()
    lifts=list(expand(old,data,'split'))
    assert len(lifts)==504 and lifts==list(expand(old,data,'arithmetic'))
    assert Counter(r['torsion'] for r in lifts)=={1:224,2:280}
    print('All centered classes and their unramified orbits checked: 224 + 280 = 504.')
    for name,rows in (('swan-six-comparison.csv',data),('swan-six-centered.csv',lifts)):
        if write:
            Path(name).write_bytes(as_csv(rows))
        assert Path(name).read_bytes()==as_csv(rows)
    reconstruction(old,lifts)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--csv',action='store_true',help='regenerate both tables')
    run(parser.parse_args().csv)
