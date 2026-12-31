"""Finite unequal-level phase checks for GL(8), Swan six, residue field of size two."""
from collections import Counter
from itertools import combinations, product
import argparse, csv, io, hashlib, json
from pathlib import Path
import s6_checks as old
from s6_checks import mul, trace, sq
import S6p_lower_one as lower
import S6p_upper_matrix as upper
import S6pm_digits as digits
import S6p1_cubic as cubic
import S6pm_probes as probes4, S6p_towers as towers
from contextlib import redirect_stdout

bits = list(product(range(2),repeat=3))
def norm8(n):
    return (n%8)*3

def all_upper(line,h,k):
    return tuple((r*line+12*(h*e+k*(r+p)))%24 for r,e,p in bits)

def low1(r,a,b,c,i):
    if r==1:
        return (0,12,12)
    if r==3:
        return (0,12*(1-b),12*(1-b))
    return (1-b,*[(2*i+v*(b-1)+12*(1+(1-b)*c))%24 for v in (6,18)])

def first(data):
    raw = {(g,j,l):[norm8(x) for x in values] for g,j,l,w,*values in data['octic_cubic']}
    half = {(j,l,f): (y-x)%8 for j,l,f,x,y in data['quadratic']}
    masks = {}
    for r,a,b,c,B in digits.rows():
        observed=digits.values(r,a,b,c,B)
        expected=(0,a^b,0,0,a) if r<5 else (1^b,c,0,b,b*(1^c))
        assert observed==expected
        masks[r,a,b,c]=observed
    assert len(masks)==10
    split=Counter()
    for r,a,b,c,k in old.s6_standard.run()[0]:
        for z in ([3*k+6*l for l in range(4)] if r==5 else [12*k]*2):
            split[r,a,b,c,z]+=1
    matched=Counter()
    for lab,v,i in old.torsion_one():
        b=c=0
        if lab.startswith(('L1.','L3.')):
            g,j,*extra=map(int,lab[1:].split('.'))
            l=extra[0] if extra else 0
            b=j%2
            c=l^b if g==1 else 0
            r,a=(5,0) if g==1 else (3,0)
            d=half[j,l,1]//4 if g==1 else 0
            if g==1:
                assert half[j,l,1]==half[j,l,2]
            lo=(d,*raw[g,j,l])
            hi=tuple(norm8(-2*j*R+4*j*(l*R+E) if g==1 else 4*j*R) for R,E,P in bits)
        else:
            r=1 if min(v)==19 else 3
            a=int(lab.startswith('L.'))
            b=int(lab.startswith('L.I'))
            lo=(0,12*(1-b),12*(1-b))
            hi=tuple(12*R*int(lab.startswith(('L.D','L.J'))) for R,E,P in bits)
        matched[r,a,b,c,i]+=1
        assert low1(r,a,b,c,i)==lo
        line=(12*(a+b) if r!=5 else 2*i+12*b*(1+c))%24
        assert all_upper(line,b*(r==5),0)==hi
        yield (1,lab,v,i,lo,line,b*(r==5),0)
    assert matched==split

def ell_table(c,a,p,l):
    z=mul(c,a)
    return (0,p,l,(p+l+2*trace(mul(z,2)))%4)

def apply_frob(row):
    c,a,p,l,m=row
    return (sq(c),sq(a),p,ell_table(c,a,p,l)[3],2*m%3)

def second():
    labels=set()
    for c,a,p,l,m in product(range(1,4),range(4),range(4),range(4),range(3)):
        z=mul(c,a)
        if p%2!=trace(z) or l%2!=trace(mul(z,3)):
            continue
        u=ell_table(c,a,p,l)
        for x,y in product(range(4),repeat=2):
            assert (u[x]+u[y]+2*trace(mul(z,mul(x,y)))-u[x^y])%4==0
        labels.add((c,a,p,l,m))
    assert len(labels)==144
    log={1:0,2:1,3:2}
    fixed=sorted(k for k in labels if k==apply_frob(k))
    assert len(fixed)==4
    def signature(row):
        c,a,p,l,m=row
        u=ell_table(c,a,p,l)
        i=(-6*u[a]-8*log[c]*m)%24
        d=trace(mul(a,sq(c)))
        g=trace(mul(a^1,sq(c)))
        h=(1+d+int(a!=0)+trace(a))%2
        # Direct norm of the second argument after the cubic restriction.
        x,y=mul(a^1,sq(c)),sq(mul(a,sq(c)))
        assert (g,h)==(x^sq(x),y^sq(y)^mul(x,sq(x)))
        lo=(d,*[(-6*p-v*g+12*h)%24 for v in (6,18)])
        h2,h3,h4=trace(mul(c,a)),trace(a),trace(c)
        Q=(6*u[c]+12*h2)%24
        assert 2*Q%24==12*h3
        hi=tuple((-Q*r+12*((h2+h3)*r+h3*e+h4*f))%24 for r,e,f in bits)
        line=(-6*u[c]+12*(h3+h4))%24
        assert hi==all_upper(line,h3,h4)
        return i,lo,line,h3,h4
    baseline={n:(v,2*i) for n,v,i in old.torsion_two()}
    for row in sorted(labels):
        f=apply_frob(row)
        assert f in labels and apply_frob(f)==row and signature(row)==signature(f)
        if row>=f:continue
        c,a,p,l,m=row
        i,lo,line,h3,h4=signature(row)
        if a:
            # Actual monomial formula, using the field and line coordinates of section 6.
            k=('K',a,mul(c,a),p,l,m)
            lab='.'.join(map(str,min(k,old.conjugate(k))))
            assert 2*old.fourth(k)==i
            v,ref=baseline[lab]
            assert ref==i
            for z in range(1,4):
                norm=mul(c,int(a!=z))
                displacement=mul(mul(c,sq(a)),z)
                assert trace(c^norm^displacement)==trace(c^mul(mul(c,a),sq(z)))
        else:
            # Tower characters, c=r^2. Recover e from the two trace probes.
            e,=[e for e in range(4) if
                tuple(2*trace(mul(mul(c,e),x)) for x in range(4))==ell_table(c,a,p,l)]
            k=('R',sq(c),e,m)
            lab='.'.join(map(str,min(k,old.conjugate(k))))
            v,ref=baseline[lab]
            assert ref==i
            if c==1 and p==0:
                assert lo==(0,12,12) and line==0
        yield (2,lab,v,i,lo,line,h3,h4)

def size_counts(keys):
    return dict(sorted(Counter(Counter(keys).values()).items()))

def invariants(t,v):
    pivot=next((j for j,s in enumerate(v) if s%2),None)
    assert (pivot is None)==(t==2)
    terms=[]
    for j,s in enumerate(v):
        if j==pivot:
            e,f=2,0
        else:
            e,f=1,s%2
        shift=e*s-(v[pivot] if f else 0)
        k,=[k for k in range(4) if (6*k-shift)%8==0]
        assert all((z*(shift-6*k))%8==0 for z in range(8))
        label=['R0','R1','Cplus','Cminus']
        terms.append((label[j],e,label[pivot] if f else '',k))
    return terms

def run():
    if not __debug__:raise RuntimeError("Use Python without optimization")
    assert old.run()[0]==Path(__file__).with_name('swan-six-conductors.csv').read_bytes()
    with redirect_stdout(io.StringIO()):
        upper.main()
        probes4.main()
    tests=sum(cubic.test(d,g,k) for d,g in [(8,1),(8,3),(4,1)] for k in (3,4))
    assert tests==264
    data=lower.verify()
    rows=[*first(data),*second()]
    assert len(rows)==len({(t,lab) for t,lab,*_ in rows})==98
    assert {(lab,v,i) for t,lab,v,i,*_ in rows if t==2}=={(n,v,2*z) for n,v,z in old.torsion_two()}
    assert Counter((v,i) for t,lab,v,i,*_ in rows if t==2)==Counter((v,2*i) for n,v,i in old.torsion_two())
    base=[]
    probes=[]
    centered=[]
    out=io.StringIO(newline='')
    w=csv.writer(out,lineterminator='\n')
    w.writerow(['torsion','coordinate','lifts','sw_R0','sw_R1','sw_Cplus','sw_Cminus',
                'I_24','alpha','cubic_i_24','cubic_minus_i_24','line_24','B','C','group'])
    groups={}
    target=io.StringIO(newline='')
    tw=csv.writer(target,lineterminator='\n')
    tw.writerow(['group','coordinate','quartic','power','divide_by_quartic','divide_by_standard_power'])
    for t,lab,v,i,lo,line,b,c in rows:
        base.append((t,v,i))
        probes.append((*lo,*all_upper(line,b,c)))
        key=(base[-1],probes[-1])
        g=groups.setdefault(key,len(groups)+1)
        w.writerow([t,lab,8//t,*v,i,*lo,line,b,c,g])
        tw.writerows([[g,lab,*term] for term in invariants(t,v)])
        for j in range(4):
            centered.extend([(key,i+24*j)]*(2//t))
    subsets={}
    for n in range(1,4):
        for idx in combinations(range(3+len(bits)),n):
            subsets[idx]=len({(k,tuple(p[j] for j in idx)) for k,p in zip(base,probes)})
    line=3+bits.index((1,0,1))
    stats=dict(upper_cubic_checks=tests,tower_probe_checks=towers.run(),lower_octic_cubic_pairs=2*len(data['octic_cubic']),
               lower_octic_quadratic_checks=len(data['quadratic']),families=len(rows),
               lifts=len(centered),previous_groups=len(set(base)),new_groups=len(groups),
               by_torsion=[size_counts((k,p) for k,p in zip(base,probes) if k[0]==t) for t in (1,2)],
               family_groups=size_counts(zip(base,probes)),centered_groups=size_counts(centered),
               line_only=subsets[line,],cubic_only=subsets[1,],line_and_cubic=subsets[1,line],
               upper_bounds_by_number_of_probes=[max(x for k,x in subsets.items() if len(k)==n) for n in (1,2,3)],
               D_cubic_line=subsets[0,1,line])
    blob=out.getvalue().encode('ascii')
    stats['sha256']=hashlib.sha256(blob).hexdigest()
    goal=target.getvalue().encode('ascii')
    stats['target_sha256']=hashlib.sha256(goal).hexdigest()
    assert len(goal.splitlines())==393
    assert stats['family_groups']=={1:72,2:4,3:6}
    assert stats['centered_groups']=={1:208,2:80,3:24,4:16}
    assert stats['upper_bounds_by_number_of_probes']==[60,76,82]
    assert len(groups)==stats['D_cubic_line']==82
    return blob,goal,stats

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--csv',action='store_true')
    args=ap.parse_args()
    blob,goal,stats=run()
    for name,body in [('swan-six-unequal.csv',blob),('swan-six-targets.csv',goal)]:
        file=Path(__file__).with_name(name)
        if args.csv:file.write_bytes(body)
        assert file.read_bytes()==body
    print(json.dumps(stats,indent=2))
