"""Exact checks for START-SEVEN. No optimized mode, no network or randomness."""
import csv
from io import StringIO
from pathlib import Path
from itertools import combinations,product
import sys
import S7_lines as L
import S7_octic as O
import S7_lower_octic as C
import S7_matrix as M
import S7_wild as E
from s7_decode import decode


def uniform(n):
    # Direct-product coordinates for the binary unit group.
    b=n//2
    sizes=[1<<(((n-1)//j).bit_length()) for j in range(1,n,2)]
    r=sizes[0]
    elems={():1}
    for i,s in enumerate(sizes):
        step=2*i+1
        nxt={}
        for a,z in elems.items():
            u=z
            for k in range(s):
                nxt[a+(k,)]=u
                u=(u^(u<<step)) & ((1<<n)-1)
            assert u==z
        elems=nxt
    coord={v:k for k,v in elems.items()}
    assert sorted(coord)==list(range(1,1<<n,2))
    # Verify generation by all polynomials of degree <= b, by reduction mod squares.
    pivots={}
    for z in range(1,1<<(b+1),2):
        mask=sum((a&1)<<i for i,a in enumerate(coord[z]))
        while mask and mask.bit_length() in pivots: mask^=pivots[mask.bit_length()]
        if mask:pivots[mask.bit_length()]=mask
    assert len(pivots)==b
    # Exact DFT of the top-degree indicator in Z[zeta_r].
    # Keep a vector of coefficients, fold only at the end.
    D={key:[v>>(n-1)]+[0]*(r-1) for key,v in elems.items()}
    for i,s in enumerate(sizes):
        result={}
        for key in elems:
            v=[0]*r
            for h in range(s):
                w=D[key[:i]+(h,)+key[i+1:]]
                d=(h*key[i]*(r//s))%r
                for j,a in enumerate(w):
                    v[(j+d)%r]+=a
            result[key]=v
        D=result
    count=0
    for key,v in D.items():
        if not key[-1]:continue
        def ev(z):
            return sum(a*c*(r//s) for a,c,s in zip(key,coord[z],sizes))%r
        A=0
        for j in range(b,n):
            u=ev(1|(1<<j))
            assert u in (0,r//2)
            if u:A|=1<<(n-1-j)
        assert A&1
        target=ev(A)
        v[target]+=1<<(b-1)
        assert v[:r//2]==v[r//2:],(n,key,A,target,v)
        count+=1
    assert count==1<<(n-2)
    return count


def invariant(k):
    a,b,c,u,v=k
    return (-(a+2*b)*u-(c^(a*b))*v)%8


def lower(k):
    a,b,c,u,v=k
    return (4*a,(4*b+2*a)%8,(4*b-2*a)%8,
            4*((a+a*b+c)%2),4*((a*b+c)%2),
            (4*(a*b+b+c)-2*a)%8,(4*(a*b+b+c)+2*a)%8)


def data():
    tags=list(L.probes())
    fields=[f for _,_,f in tags]
    assert fields==[3,7,11,13,19,31,25]
    for k in L.matrices():
        H=L.split(k)
        vals=[H[z] for z in range(129,256,2)]
        cnt=[vals.count(i) for i in range(8)]
        cnt[invariant(k)]+=8
        assert cnt[:4]==cnt[4:]
    lines=[]
    seen=set()
    for key,k,vals in L.join():
        g,h,j,l,r=key
        assert k[:3]==((1,r,j%2) if g==1 else (0,0,int(g==3)))
        assert invariant(k)==(-j if g==1 else 2*l if g==3 else 0)%8
        w,*four=O.compute(*key)
        assert lower(k)[1:3]==tuple(C.factors(*key))
        assert lower(k)[3:]==tuple((x+t-4*w)%8 for x,t in zip(four,(0,0,2,-2)))
        assert L.tate(key,1,1,True)==vals[3]
        if (g,h) not in seen:
            assert L.tate(key,2,2,True)==vals[7]
            seen.add((g,h))
        lines.append((('O',*key),k,vals))
    assert len(lines)==44 and len(seen)==4
    for key,k,vals in E.rows():
        assert k[:3]=={'I':(0,1,1),'P':(0,1,0),'H':(0,0,0)}[key[0]]
        lines.append((key,k,vals))
    assert len(lines)==len({lab for lab,_,_ in lines})==64
    assert {k for _,k,_ in lines}==set(L.matrices())
    columns=['family','a','b','c','U8','V8','I8','D','Lplus','Lminus','R0','R1','Cplus','Cminus']
    columns+=['H'+str(f) for f in fields]
    out=[columns]
    center=[['family','W64','a','b','c','U8','V8','H3','H7','H11']]
    signatures={}
    for label,k,vals in lines:
        name='.'.join(map(str,label))
        assert set(vals)==set(fields)
        assert all(vals[f]==L.split(k)[f] for f in fields)
        out.append([name,*k,invariant(k),*lower(k),*(vals[f] for f in fields)])
        z=tuple(vals[f] for f in (3,7,11))
        assert z not in signatures
        signatures[z]=name
        lifts=sorted((invariant(k)+8*7*i)%64 for i in range(8))
        assert len(set(lifts))==8
        for w in lifts:center.append([name,w,*k,*z])
    assert len(center)==513 and len({(row[1],*row[-3:]) for row in center[1:]})==512
    def separates(t,standard):
        return len({(invariant(k) if standard else 0,*(v[j] for j in t)) for _,k,v in lines})==64
    for std in (False,True):
        sizes=[sum(separates(t,std) for t in combinations(fields,d)) for d in (1,2,3)]
        print('Separating fixed subsets of seven by size 1, 2, 3 (include standard = %s):'%std,sizes)
        assert sizes[0]==0 and sizes[2]>0
        if not std:assert sizes[1]==0
    print('64 families, 448 line quotients, 512 centered rows. Three probes H3 H7 H11 suffice.')
    print('All 44 binary and four quadratic-residue sample sums reproduced by full Tate enumeration.')
    return out,center


def table(path,rows):
    s=StringIO()
    csv.writer(s,lineterminator='\n').writerows(rows)
    buf=s.getvalue().encode('ascii')
    dest=Path(path)
    if sys.argv[1:]==['--csv']:dest.write_bytes(buf)
    assert dest.read_bytes()==buf


if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions required')
    if sys.argv[1:] not in ([],['--csv']):raise SystemExit('use --csv to regenerate both tables')
    M.check()
    C.check()
    O.check()
    print('Primitive characters checked by exact Fourier sums:',{n:uniform(n) for n in range(2,15,2)})
    families,lifts=data()
    table('swan-seven.csv',families)
    table('swan-seven-centered.csv',lifts)
    for name,w,a,b,c,u,v,*h in lifts[1:]:
        x=decode(*h,w)
        assert [x[j] for j in ('family','a','b','c','U8','V8','W64')]==[name,a,b,c,u,v,[w]]
    accepted=0
    for h in product(range(8),repeat=3):
        try:decode(*h)
        except ValueError:continue
        accepted+=1
    assert accepted==64
    print('Decoder: 512 lifts recovered, 64 accepted triples and 448 rejected triples.')
    print('Both tables verified byte for byte.')
