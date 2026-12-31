"""Check the discrete examples in the illustrated edition. Standard library only.

This checks the arithmetic behind the artwork. It neither reads rendered
pixels nor establishes the local hypotheses in the manuscript.
"""
from collections import Counter
from itertools import product
from pathlib import Path
from fractions import Fraction
import csv
import check_wild675 as k

ROOT = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Use Python with assertions enabled.")


def rows(name):
    with (ROOT / 'data' / (name+'.csv')).open(encoding='utf8',newline='') as f:
        yield from csv.DictReader(f)


# 1 and 2. Given the two additive characters and the exterior sign.
for a, b in ((1,-1),(1j,-1j)):
    assert (a-b)/2 == a and -a/a == -1
for m, answer in [(4,(2,3,2)), (6,(3,4,4))]:
    j, b = m+1-3, 3
    r, l = sorted((j,b))
    assert (r,l,2**(r-1)) == answer and r+l == m+1

# 3. Sum directly over all four-bit z, including the constrained bit.
sums = []
for p in range(8):
    terms = [(-1)**((12 & z).bit_count()) for z in range(16)
             if ((8+p) & z).bit_count() % 2]
    assert len(terms) == 8
    sums.append(sum(terms))
assert sums == [0,0,0,0,-8,0,0,0]
# 4. The slice at x = 0 and the order along the twist orbit.
pairs = [(y,z) for y,z in product(range(8), repeat=2)
         if y%2 == (y+z)%4 == 0]
assert pairs == [(0,0),(0,4),(2,2),(2,6),(4,0),(4,4),(6,2),(6,6)]
assert [(56*j)%64 for j in range(8)] == [0,56,48,40,32,24,16,8]
# 5. Transpose involution and its four local weights.
assert len({tuple(sorted((i,j))) for i,j in product(range(8),repeat=2) if i!=j}) == 28
assert [(-1)**(x*y) for x,y in product((0,1),repeat=2)] == [1,1,1,-1]
print('Figures 1-5 passed. Two depths, Walsh sums, eight accepted pairs and transpose weights.')

# 6. Binary polynomial arithmetic, least significant bit first.
def mul(a,b):
    v = 0
    while b:
        if b&1:
            v ^= a
        a <<= 1
        b >>= 1
    return v


def rem(a,b):
    while a.bit_length() >= b.bit_length():
        a ^= b << (a.bit_length()-b.bit_length())
    return a


for mask, r16 in [(283,94),(379,3)]:
    assert rem(1<<16,mask) == r16 and rem(1<<256,mask)==2
    assert all(rem(mask,d) for d in range(2,32))
assert (mul(283,33)&63) == (379&63)
a = Counter((int(row['P_mask']), int(row['u']), int(row['v']),int(row['w5']))
            for row in rows('full-degree-eight'))
assert a[283,1,1,0] == a[379,1,1,1] == 255
cuts = {(m,w): w//(w-m) for m in range(1,5) for w in range(m+1,2*m+1)}
assert list(cuts.values()) == [2,3,2,4,2,2,5,3,2,2]
assert [p for p,h in cuts.items() if h == 5] == [(4,5)]
# 7 and 8. Frobenius order, inverse fifth power, normalization.
assert [i*5%8 for i in range(8)] == [0,5,2,7,4,1,6,3]
assert 5**2%8 == 1 and (2**12)*Fraction(1,64)**2 == 1
print('Figures 6-8 passed. Ten cuts, two irreducible masks, Frobenius order and fixed vector norm.')

# 9. Check the worked quartic in the entire centered table.
ct = []
for row in rows('wild-quadratic'):
    a,i,j,r,e0,e1 = [int(row[s]) for s in ('d_exp','z_exp','delta_exp','lift','W30_0','W30_1')]
    if a == 3:
        ct.append((-2*14*j%15,(e0-e1)%30,e0%2))
        if (i,j,r)==(8,4,1):
            assert (e0,e1)==(14,6)
assert [sum(x[:i]==(8,8,0)[:i] for x in ct) for i in range(4)] == [450,30,2,1]
d = k.POW[3]
c = [d ^ k.POW[(3*(1<<i))%15] for i in (1,2,3)]
assert [k.INDEX[x] for x in c] == [2,10,1] and k.INDEX[d^1]==14
assert (k.inv(c[0]) ^ k.inv(c[1]) ^ k.inv(c[2])) == k.POW[1]
assert k.trace(k.POW[9])==1
# 10 and 11. Binary digit sums and the transposed pairs of positions.
assert [x^y for x,y in product((2,3),repeat=2)]==[0,1,1,0]
for weights, pairs in [
    ([0,-1,-2,-3],[(1,3),(2,4)]),([0,-3,-6,-9],[(1,3),(2,4)]),
    ([0,-2,-4,-6],[(1,2),(1,4),(2,3),(3,4)]),([0,-2,-3,-5],[(1,2),(3,4)])]:
    assert [(i+1,j+1) for i in range(4) for j in range(i+1,4)
            if (weights[i]-weights[j])%4==2] == pairs
# 12. The 108 centered entries with torsion one and interior Swan two.
seen = set()
for row in rows('wild-quartic'):
    if row['kind'] == 'twoTorsionOne':
        i = int(row['lift'])
        contact = {'1':'q1','2':'qd','3':'qd2'}[row['contact_F4']]
        assert int(row['rel8_line']) == i*12%8
        assert int(row['rel8_'+contact]) == i*22%8
        seen.add((row['row'],i))
assert len(seen) == 108
print('Figures 9-12 passed. Quartic inverse, sector sums, four bases and 108 centered shifts.')

# 13. Accumulate columns by rank with the inclusive floor cutoff.
by_swan = ((1,1),(1,1,5,4),(2,1,2,19,8,16),(3,1,5,4,73,16,98,64))
budgets = []
for j in range(8):
    v = [sum(a[:r*j//4+1]) for r,a in enumerate(by_swan,1)]
    budgets.append((sum(v[:3]),sum(v)))
assert budgets == [(4,7),(4,8),(6,15),(8,21),(33,119),(33,135),(45,245),(61,325)]
# 14. Counts after trace reduction. check_induction.py evaluates the signs by matrices.
for f,r,pos,neg in [(4,1,2016,2080),(2,1,1,3),(2,2,136,120)]:
    dim = f*r*(f*r-r)
    assert pos+neg == 2**dim and pos-neg == (-1)**r * 2**(dim//2)
print('Figures 13-14 passed. All eight test budgets and three reduced sign multiplicities.')
