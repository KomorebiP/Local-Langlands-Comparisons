"""Binary GL(8) Swan 5. Exact finite checks and reproducible index of the proposed comparison."""
import argparse
from collections import Counter
import csv
from fractions import Fraction as Q
import hashlib
import io
from itertools import combinations, permutations, product
import json
from pathlib import Path
import S5a_checks as arithmetic
import S5a_H as plane
import S5d_checks as deep
import S5m_octic as octic
import s5_primitive as witt


def check(value, why):
    if not value:
        raise ArithmeticError(why)


def determinant(a, b):
    # Integer norm of Y X^3 - t (1+a X+(b+Y)X^2) modulo X^5-Y.
    # Each entry consists of coefficient, t-exponent, Y-exponent.
    d = Counter()
    entries = [((-1,1,0),), ((-a,1,0),), ((-b,1,0),(-1,1,1)), ((1,0,1),), ()]
    for perm in permutations(range(5)):
        sign = (-1)**sum(i>j for k,j in enumerate(perm) for i in perm[:k])
        for terms in product(*(entries[(j-i)%5] for i,j in enumerate(perm))):
            c, t, y = sign, 0, sum(j<i for i,j in enumerate(perm))
            for unit, vt, vy in terms:
                c *= unit
                t += vt
                y += vy
            d[t,y] += c
    check(d[5,0] == -1 and d[0,8] == 1, 'norm endpoints')
    check(d[4,2] == 5*(a*a-b) and d[2,5] == -5*a, 'norm coefficients')
    check(all(8*t+5*y>=40 or c==0 for (t,y),c in d.items()), 'coefficient bounds')
    return [d[4,2],d[2,5]]


def newton():
    # Universal power sums before reducing modulo 2.
    for T in (1, 2, 3):
        p = [8,-1]
        for k in range(2,11):
            p.append(-p[k-1] if k<8 else -p[k-1]-T*p[k-8])
        check(p[5]==-1 and p[10]==1-10*T and (p[5]**2-p[10])//2==5*T, 'reciprocal')
    for g in (1,3):
        jump=Q(5*g,7)
        k=24-5*g
        gamma=48-5*g
        line=4*(5*(5-g))-3*k
        if g==3:
            check((k,gamma,line)==(9,33,13) and 2*Q(20+15,8)-jump>6,'strict row')
        else:
            check((k,gamma,line)==(19,43,23) and 2*Q(22+5,8)-jump>6,'displaced row')
            check(2*Q(22+57,4)-k>20 and [8*x-25*i for i,x in [(2,9),(3,14),(4,15)]]==[22,37,20], 'quartic norm')


def sources(data):
    """Input phases of the arithmetic table, indexed by the ordered pair of cubic values."""
    out = {}
    def add(key, item):
        check(key not in out, 'arithmetic collision')
        out[key]=item
    for f,r,h,det,w,st,p,q in data['monomial']:
        label = f'M{r}.{h//4}' if f==3 else f'N{r}'
        add((p,q),(label,st,det,w))
    # I,J are indexed by their cubics as in S5-arith section 4.1.
    for p in range(0,8,2):
        add((p,p),(('I' if p%4==0 else 'J')+str(p),0 if p%4==0 else 4,None,None))
    for e in (0,1):
        small=plane.evaluate(e)
        other=witt.evaluate(e)
        check(small['beta']==other['beta'], 'comparison of norm digits')
        check(other['sums']==[[0,128*(-1)**e],[0,-128*(-1)**e]], 'full primitive Tate sums')
        # If the survivor has beta-value b^d, the cube has exponent -2d mod 8.
        p=(-6*small['survivor'])%8
        check((3*p)%8==(2+4*e)%8, 'odd descent')
        add((p,(-p)%8),(f'H{e}',0,0,0))
    check(len(out)==16,'arithmetic count')
    return out


def separation(rows):
    # All row-dependent parts of factors in ranks 1..4, using exponent /64.
    # Remove constants depending only on the test and put all centered tame
    # or shallow rank r values W^r with g=1 together.
    cols={f'W^{m}': [m*r['W64']%64 for r in rows] for m in range(1,5)}
    for key,m in [('D8',2),('Bstar8',4),('Bj8',4),('Pcenter8',4)]:
        cols[key]=[(m*r['W64']+8*r[key])%64 for r in rows]
    for key in ('cubic_plus8','cubic_minus8','quartic_self8','quartic_other8','level1_R1_8'):
        cols[key]=[8*r[key] for r in rows]
    cols['constant']=[0]*len(rows)
    def n(keys):
        return len(set(zip(*(cols[k] for k in keys))))
    cubic=('cubic_plus8','cubic_minus8')
    no_cubic=n([k for k in cols if k not in cubic])
    rank1=n(['W^1','level1_R1_8'])
    rank2=n(['W^1','level1_R1_8','D8'])
    check((rank1,rank2,no_cubic)==(88,96,96),'exact rank thresholds')
    pairs=list(combinations(cols,2))
    best=max(n(keys) for keys in pairs)
    check(no_cubic<128 and best<128, 'lower bounds on rank and number')
    for probe in cubic:
        check(n(['W^1',probe])==96, 'collisions with one cubic')
        check(n(['W^1',probe,'level1_R1_8'])==128, 'three small tests')
        for row in rows:
            a=row[probe]%2
            b=(row['level1_R1_8']//4)^a
            j=(-row[probe]+(2 if probe==cubic[0] else 6)*(b-1)+4*b*(1+a))%8
            z=13*(row['W64']-32*a)%64
            check((a,b,j,z)==tuple(row[k] for k in ('a','b','U8','z64')), 'explicit inverse')
    return dict(patterns=len(cols),pairs=len(pairs),max_pair=best,rank1=rank1,rank2=rank2,
                without_Swan2_cubics=no_cubic,three_tests=128)


def build():
    if not __debug__:
        raise RuntimeError('Run without Python optimization, since imported checks use assertions')
    newton()
    dets=[determinant(a,b) for a,b in product(range(2),repeat=2)]
    mat=deep.run()
    data=arithmetic.run()
    table=sources(data)
    sums=[octic.run(g) for g in (1,3)]
    quartic={}
    for block in sums:
        for r,h,test,*rest in block['rows']:
            label=f'M{r}.{h//4}' if block['g']==1 else f'N{r}'
            quartic[label,test]=rest[-1]
    check(len(quartic)==20, 'octic quartic sums')
    shallow=Counter()
    rows=[]
    for a,b,j,p,q in mat['rows']:
        label,st,det,w=table[p,q]
        if label.startswith('M'):
            check((a,b)==(1,1-int(label[-1])), 'octic level one')
        else:
            check((a,b)==(0,int(label[0] in 'IJ')), 'other level one')
        if label[0] in 'MN':
            for test in (2,6):
                check(quartic[label,test]==4*b, 'quartic nonselfdual')
        d=(-2*j+4*a*(1+b))%8
        bj=(-2*j+4*a*b)%8
        shallow[st,d,bj]+=1
        for shift in range(8):
            z=(j*(a+2*b))%8+8*shift
            W=(32*a+5*z)%64
            check(W%8==st and (z-j*(a+2*b))%8==0, 'standard')
            twist=''
            if w is not None:
                twist=(13*(W-8*w))%64  # inverse of five mod 64
                check((twist+det)%8==0 and (8*w+5*twist-W)%64==0, 'arithmetic normalization')
            rows.append(dict(family=label,a=a,b=b,U8=j,shift=shift,z64=z,W64=W,arith_twist64=twist,
                             D8=d,Bstar8=4*a,Bj8=bj,Pcenter8=4*a,
                             cubic_plus8=p,cubic_minus8=q,quartic_self8=4*a,quartic_other8=4*b,
                             level1_R1_8=4*((a+b)%2),sw_D=10,sw_B=20,sw_cubic2=16,sw_quartic3=24))
    check(sorted(shallow.values())==[2]*6+[4], 'shallow multiplicities')
    check(len(rows)==len({(r['cubic_plus8'],r['cubic_minus8'],r['W64']) for r in rows})==128,'lift separation')
    check(Counter(r['family'][0] for r in rows)==dict(M=64,N=16,I=16,J=16,H=16),'lift counts')
    check(all(5*r!=8*w for r in range(1,5) for w in range(1,5)),'no equal depth')
    buf=io.StringIO(newline='')
    writer=csv.DictWriter(buf,fieldnames=list(rows[0]),lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    content=buf.getvalue().encode('ascii')
    summary=dict(families=len(table),lifts=len(rows),separation=separation(rows),shallow_multiplicities=sorted(shallow.values()),
                 cubic_signatures=len({(r['cubic_plus8'],r['cubic_minus8']) for r in rows}),
                 norm_coefficients=dets,quadratic_comparisons=len(data['quadratic_sums']),
                 octic_quartic_sums=len(quartic),octic_quartic_terms=sum(d['units']*len(d['rows']) for d in sums),
                 full_primitive_sums=4,primitive_terms=4*8192,
                 index_sha256=hashlib.sha256(content).hexdigest())
    return content,summary


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--csv',action='store_true',help='regenerate the index')
    args=ap.parse_args()
    content,summary=build()
    path=Path(__file__).with_name('swan-five.csv')
    if args.csv:
        path.write_bytes(content)
    check(path.read_bytes()==content,'stored index differs from calculation')
    print(json.dumps(summary,indent=2))
