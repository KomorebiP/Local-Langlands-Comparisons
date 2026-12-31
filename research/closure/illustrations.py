"""Recompute the data in Figures 3, 7, 8 and 11 using integer arithmetic."""
import csv
from collections import Counter
from itertools import permutations
from pathlib import Path
import sys
from matrices import S, s, bit, mat, multiply, scale, basis, transpose

# Original code orders states by bit mask. The figure orders them by
# f_0,...,f_3, followed by their complements.
order=[1<<i for i in range(4)]+[15^(1<<i) for i in range(4)]
def entries():
    col={1:[1]*8}
    for _ in range(4):
        for state,signs in list(col.items()):
            for j in range(4):
                w=state^(1<<j)^(1<<((j+1)%4))
                result=[x*s((j==0)+bit(v,j+1)) for x,v in zip(signs,basis)]
                assert col.setdefault(w,result)==result
    H=mat(lambda v,w:col[w][basis.index(v)])
    B=mat(lambda v,w:s(w)*int(v==S(w)))
    assert multiply(H,H)==scale(B,-8)
    assert multiply(H,transpose(H))==scale(mat(lambda v,w:int(v==w)),8)
    assert all(H[i][0]==1 for i in range(8))
    assert all(H[1][i]==1 for i in range(8))
    lines=[]
    for key,M in [('signentries',H),('shiftentries',scale(B,-1))]:
        cells=[]
        for i,v in enumerate(order):
            for j,w in enumerate(order):
                x=M[basis.index(v)][basis.index(w)]
                if x: cells.append(f'{j}/{i}/{x}')
        lines.append('\\def\\'+key+'{'+','.join(cells)+'}')
    return '\n'.join(lines)+'\n'

def histogram():
    from five.compare import character, norm_pullback, quotient
    rho=norm_pullback(2,6)
    twist={d:rho[d]+j for d,j in ((1,1),(3,4),(5,4))}
    assert [rho[i]%8 for i in (1,3,5)]==[6,2,0]
    assert [twist[i]%8 for i in (1,3,5)]==[7,6,4]
    def counts(char):
        c=character(6,char)
        h=[0]*8
        for f in range(1,128,2): h[(4*(f>>6)-c(f))%8]+=1
        return h
    a,b=map(counts,(rho,twist))
    def reduce(h):return tuple(h[i]-h[i+4] for i in range(4))
    assert reduce(a)==(8,0,-8,0) and reduce(b)==(0,8,0,8)
    assert quotient(reduce(b),reduce(a))==3
    return '\\def\\gausspairs{'+','.join(f'{i}/{a[i]}/{b[i]}' for i in range(8))+'}\n'

def offsets():
    # A permutation selects one cell per row and column. Each power
    # of V_0^5 contributes a power of w_0. Only degrees below 15 matter.
    rows=[]
    for a,b in [(0,0),(1,0),(0,1),(1,1)]:
        allowed={0,1,2*a,4*b}
        h=Counter()
        for p in permutations(range(5)):
            values=[(j-i)%5 for i,j in enumerate(p)]
            assert sum(values)%5==0
            if set(values)<=allowed:
                h[sum(values)]+=1
        assert h[0]==1 and h[5]%2==1-b and h[10]%2==(a+b+a*b)%2
        rows.append(f'{a}/{b}/{h[5]}/{h[10]}')
    assert rows[1]=='1/0/11/1'
    return '\\def\\offsetcounts{'+','.join(rows)+'}\n'

def patterns():
    file=Path(__file__).resolve().parents[1]/'companion'/'supplement'/'swan-six-unequal.csv'
    with file.open(encoding='utf-8',newline='') as f:
        items=list(csv.DictReader(f))
    grouped=Counter((int(x['torsion']),tuple(sorted(int(x['sw_'+y]) for y in ('R0','R1','Cplus','Cminus')))) for x in items)
    assert len(items)==len({x['coordinate'] for x in items})==98
    assert len(grouped)==7
    cells=[]
    for i,((t,v),count) in enumerate(sorted(grouped.items(),reverse=True)):
        assert t in (1,2) and min(v)>=18 and max(v)<=24
        assert (t==1)==any(s%2 for s in v)
        cells.append('/'.join(map(str,(i,t,*v,count,count*8//t))))
    assert sum(c*8//t for (t,v),c in grouped.items())==504
    return '\\def\\patternrows{'+','.join(cells)+'}\n'

if __name__=='__main__':
    if not __debug__: raise RuntimeError("Assertions must be enabled")
    for name,compute in [('figures/Entries.tex',entries),('five/Histogram.tex',histogram),
                         ('five/Permutations.tex',offsets),('figures/Patterns.tex',patterns)]:
        file=Path(__file__).parent/name
        data=compute()
        if '--write' in sys.argv:
            file.write_text(data,encoding='utf-8',newline='\n')
        assert file.read_text(encoding='utf-8')==data, name
    print("Verified both sign grids, 128 summands, 120 permutations per case, "
          "98 families and 504 centered rows.")
