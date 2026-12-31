"""Expand the 114 simultaneous orbits. Targets are consequences of the written proof."""
from collections import Counter
from itertools import product
from math import comb
from pathlib import Path
import csv
import io
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / 'worklocal'))
from check_local import columns, coord
from lower_values import expected

def expand():
    # In F_2[z]/z^10, send 1+z^j to 1+z^j/(1+z)^j by the binomial series.
    indices = (1, 3, 5, 7, 9)
    masks = [1 + sum((comb(k-1, j-1) % 2) << k for k in range(j,10)) for j in indices]
    twin = {tuple(h[1+(1<<j)] for j in indices):tuple(h[k] for k in masks) for h in coord(9)}
    assert len(twin)==256 and all(twin[twin[v]]==v for v in twin)
    data = {}
    with (here / 'tower.csv').open(newline='', encoding='utf8') as f:
        rows = list(csv.DictReader(f))
    for i,r in enumerate(rows,1):
        v = tuple(int(r['H'+str(j)]) for j in indices)
        c = (r['kind'],int(r['degree']),int(r['break_upstairs']),int(r['label']))
        orb = set()
        for w,a in product([v,twin[v]],range(1,16,2)):
            x = tuple(k*a % 16 for k in w)
            test = (*c[:3], c[3]*a % 4) if c[0]=='cubic' and c[2]==4 else c
            assert x in twin and x!=twin[x] and test in columns()
            assert x[2] in (0,8) and x[3] in (0,8) and x[4]==8
            mask = 1 + (x[3]//8)*4 + (x[2]//8)*16
            n = 9 if x[3] else {(0,0):15,(8,0):9,(8,8):3}[x[1:3]]
            branch = 'quartic' if x[3] else 'weak'
            assert branch==r['branch'] and n==int(r['tame_index'])*int(r['residue_degree'])
            target = expected(mask,*test)
            # Twisting is distinct from odd powering. The changed T^4 digit
            # contributes p4, which is 8 on precisely the break-four tests.
            shift = 8 if w!=v and x[3]==8 and c[2]==4 else 0
            assert mask == (int(r['A']) ^ (16 if w!=v and x[3] else 0))
            assert target==(int(r['swan9_target'])*a+shift) % 16
            assert n*target % 16==(int(r['tower_target'])*a+shift) % 16
            key = (x,test)
            result = (i,branch,mask,n,target,n*target % 16)
            assert data.setdefault(key,result)==result
            orb.add(key)
        assert len(orb)==int(r['orbit_size'])
    labels = {x for x,_ in data}
    assert len(rows)==114 and len(data)==418 and set(data)==set(product(labels,columns()))
    assert Counter(x[3] for x in labels)=={8:32,0:6}
    out = io.StringIO()
    writer = csv.writer(out,lineterminator='\n')
    writer.writerow('H1 H3 H5 H7 H9 kind degree break_upstairs label representative branch A tower_degree swan9_target tower_target'.split())
    for (x,test), values in sorted(data.items()):
        writer.writerow((*x,*test,*values))
    return out.getvalue().encode()

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run without optimization.')
    path = here / 'expanded.csv'
    data = expand()
    if '--write' in sys.argv:
        path.write_bytes(data)
    else:
        assert path.read_bytes()==data
    print('PASS 114 disjoint orbits cover 38 labels by 11 tests. All 418 lower targets transform correctly.')
