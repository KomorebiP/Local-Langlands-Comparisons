"""Finite checks for Four.md and Five.md. Angles in integer turns with stated denominators."""
from collections import Counter
from pathlib import Path
from itertools import product
import csv

BASE = Path(__file__).resolve().parent.parent

def read(name):
    with (BASE / ('swan-' + name + '.csv')).open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

def four():
    # Angles in 1/96. Compare every raw A label after centering.
    rows = []
    oriented = set()
    for i in range(4):
        q, a = 24*i, i % 2
        for w, m in product(range(96), repeat=2):
            if (2*w-q)%96 or (4*m+3*w-a*q)%96:
                continue
            d = (48+w+m)%96
            p = (2*w+2*m+2*q)%96
            b = (48-q)%96  # B_0. The other two multiply by the identical cube roots.
            fs = [f for f in range(96) if (8*f+q)%96 == (7*f+d+q)%96 == 0]
            assert len(fs)==1
            f, = fs
            assert (w+4*f-(3-a)*q)%96 == 0
            assert (p+14*f)%96 == 0
            assert (b+16*f-48-q)%96 == 0
            assert (2*d+14*f+2*q)%96 == 0
            oriented.add((q,w,d,p,b))
            rows.append((7,14,16,14,w*120//96))
    assert len(oriented)==32
    for where, w in [((5,10,16,12),0), ((6,12,16,11),60)]:
        rows.extend((*where,(w+60*k)%120) for k in range(8))
    keys = 'sw_D sw_Bstar sw_Bi sw_P W120'.split()
    ref = [tuple(int(r[k]) for k in keys) for r in read('four') if r['torsion']=='1']
    assert len(rows)==48 and Counter(rows)==Counter(ref)
    print('Four: 32 unique A orientations, 48 centered Swan/standard rows')

# Binary principal units modulo T^(k+1). Factor successively by smallest degree.
def digits(x,k):
    out = []
    for j in range(1,k+1):
        if x>>j & 1:
            out.append(j)
            r = j
            while r <= k:
                x ^= x << r
                r *= 2
    return out

def odd(i):
    return i//(i & -i)

def char(ds, h=0,e=0,A=0,J=0,extended=False):
    z = 0
    for i in ds:
        t = i & -i
        z += t*{1:h,3:4*e,5:4}.get(odd(i),0)
        # Tame cubic norm on each binomial
        a, power = (i//3,3) if extended and i%3==0 else (i,1)
        z += (a & -a)*power*{1:2*A,3:4*J}.get(odd(a),0)
    return z % 8

# Exact cyclotomic sums in the power basis of Z[zeta_8].
def unit_angle(terms):
    def coordinates(xs):
        v = [0]*4
        for a in xs:
            v[a%4] += 1 if a%8 < 4 else -1
        return v
    got = coordinates(terms)
    for i in range(8):
        for shifts in [[0],[-1,1]]:
            model = coordinates(i+j for j in shifts)
            scale = max(map(abs,got))
            if scale and got == [scale*n for n in model]:
                return i
    raise ValueError(got)

def tate(k,h,e,A=0,J=0,extended=True):
    def terms():
        for x in range(1,1<<(k+1),2):
            ds = digits(x,k)
            value = char(ds,h,e,A,J,extended) if extended else sum(
                (i & -i)*{1:2*A,3:4*J}.get(odd(i),0) for i in ds)
            yield 4*(x>>k)-value
    return unit_angle(terms())

# F4 elements are two-bit polynomials modulo X²+X+1.
def mul(x,y):
    a = (x if y&1 else 0) ^ ((x<<1) if y&2 else 0)
    return a^7 if a&4 else a

def quartic(h,e,d):
    # Only units with constant digit 1 survive the very last sum.
    def terms():
        for rest in product(range(4),repeat=5):
            x = (1,)+rest
            norm = 0
            for n in range(6):
                z = 0
                for i in range(n+1):
                    z ^= mul(x[i],mul(x[n-i],x[n-i]))
                assert z < 2
                norm |= z << n
            digit = x[3]^mul(x[1],x[2])^mul(x[1],mul(x[1],x[1]))
            yield 4*((x[5]^mul(d,digit))>>1)-char(digits(norm,5),h,e)
    return unit_angle(terms())

def five():
    rows = []
    for h,e in product(range(8),range(2)):
        a = h%2
        b = a^e
        u = (4*(1+(1+a)*b)+(1-2*a)*h)%8
        ell = tate(5,h,e)
        assert ell == (-h*(a+2*e))%8
        g = (tate(5,h,e,2)-ell)%8
        assert g == (-2*u+4*a*(1+b))%8
        j = (g+4*a)%8
        for d in [2,3]:
            assert (quartic(h,e,d)-2*ell)%8==j
        cubic = []
        for A in [3,1]:
            q = tate(2,0,0,A,0,False)
            angle = (4+tate(6,h,e,A)-3*q)%8
            assert angle == (4+(2*a-1)*h-2*A*(b-1))%8
            cubic.append(angle)
        for A in range(4):
            q = tate(3,0,0,A,1,False)
            assert (tate(9,h,e,A,1)-3*q)%8 == (4*(a+e*(A%2)))%8
        for c in range(64):
            if (c+ell)%8:
                continue
            w = (-3*c)%64
            z = (13*(32*a+w))%64
            rows.append((a,b,u,z,w,g,4*a,j,4*a,*cubic,4*a,4*b,4*e,10,20,16,24))
    keys = ('a b U8 z64 W64 D8 Bstar8 Bj8 Pcenter8 cubic_plus8 cubic_minus8 '
            'quartic_self8 quartic_other8 level1_R1_8 sw_D sw_B sw_cubic2 sw_quartic3').split()
    reference = [tuple(int(r[k]) for k in keys) for r in read('five')]
    assert len(rows)==len(set(rows))==128
    assert Counter(rows)==Counter(reference)
    print('Five: 128 centered numerical rows, binary and F4 Tate phases')

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    four()
    five()

