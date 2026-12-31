"""Exact integral companion checks before specialization to either characteristic.
All polynomial coefficients are integers. A dictionary entry i:c means c*t^i.
"""
from itertools import product
from fractions import Fraction
from pathlib import Path
import csv


def plus(*args):
    result = {}
    for p in args:
        for i, v in p.items():
            result[i] = result.get(i, 0) + v
    return {i: v for i, v in result.items() if v}


def scale(p, n, shift=0):
    return {i+shift: n*v for i, v in p.items() if n*v}


def mul(p, q):
    return plus(*(scale(q, n, k) for k, n in p.items()))


def powersum(poly, bound):
    # Monic polynomial, descending order.
    n = len(poly)-1
    sums = [{0:n}]
    for j in range(1, bound+1):
        terms = [mul(poly[i],sums[j-i]) for i in range(1,min(n,j-1)+1)]
        if j <= n:
            terms.append(scale(poly[j], j))
        sums.append(scale(plus(*terms),-1))
    return sums


def char_power(sums,j,n=8):
    poly = [{0:1}]
    for k in range(1,n+1):
        s = plus(*(mul(poly[k-i],sums[j*i]) for i in range(1,k+1)))
        assert all(c%k==0 for c in s.values())
        poly.append({i:-c//k for i,c in s.items()})
    return poly


def coeffs(a,b):
    p = [{0:1},{1:-1},{},{},{},{},scale({1:1},-b),scale({1:1},-a),{1:-1}]
    inv = [{0:1},scale({0:1},a),scale({0:1},b),{},{},{},{},{0:1},{-1:-1}]
    return powersum(p,40),powersum(inv,40)


def third():
    rows = []
    for a in (0,1):
        pos,neg = coeffs(a,0)
        c = char_power(pos,3)
        assert c[2] == {} and c[5] == plus(scale({2:-3},a),scale({3:-3},a*a))
        assert c[8] == {3:-1}
        assert [neg[k].get(0,0) for k in range(1,7)]==[(-a)**k for k in range(1,7)]
        assert neg[9].get(-1,0)%2==a
        for r in [3,4]:
            d = [{0:1}]+[{}]*(r-2)+[{0:-1},{-1:-1}]
            sums = powersum(d,9)
            sign = plus(*(mul(c[i],sums[i+1]) for i in range(1,9)))
            assert min(sign,default=0)>=0
            assert sign.get(0,0)%2==((1+a)%2 if r==3 else 0)
        for u in [8*a,8*a+16]: # phases modulo 32
            for x in range(32):
                if (8*x-a*u)%32:
                    continue
                w=(16*a+3*x)%32
                g=(u+16*(1+a))%32
                assert g==(16-u)%32 and (8*w-3*a*u)%32==0
                rows.append((w,g,(g+3*w)%32,(4*w)%32,(-1)**a))
    fn=Path(__file__).resolve().parent.parent/'swan-three.csv'
    with fn.open(encoding='utf-8-sig') as f:
        ref=[tuple(int(r[k]) for k in ['standard','cubic_ratio','pair_D3','pair_D4','D2_Bi_correction_sign']) for r in csv.DictReader(f)]
    assert sorted(rows)==sorted(ref) and len(set(rows))==32
    print('Swan three: integral traces, two reverse translations and 32 centered rows')

def fifth():
    for a,b in product(range(2),repeat=2):
        pos, neg = coeffs(a,b)
        c = char_power(neg,5)
        assert c[1].get(0,0)%2==a and c[2].get(-1,0)%2==(a^b)
        assert [neg[k].get(0,0)%2 for k in (1,2,5)]==[a]*3
        assert neg[25].get(-3,0)%2==a
        # Substitute D=-w^-2, w^3=t into P_A(D)D^-8 directly.
        reverse = plus(*({3*k+2*i:(-1)**i*z for k,z in p.items()} for i,p in enumerate(c)))
        assert min(reverse)==0 and reverse[0]==1
        assert (reverse.get(1,0)%2,reverse.get(2,0)%2)==(1-b,(a+b+a*b)%2)
        for i in range(1,9):
            assert min(c[i],default=0) >= -(5*i//8)
        # For the reciprocal terms at y=1/2 use the inverse characteristic polynomial.
        coeff = char_power(pos,5)
        visible = [i for i in range(1,9) if min(coeff[i],default=10)*2 <= i+1]
        assert set(visible) <= {1,3}
        for u in [a+2*k for k in range(4)]:
            for v in (2,6):
                # Digits live in F2 since v_w(2) >= 3. A coefficient
                # of 2 times w is zero here, not the square of 1+w.
                cubic = (-u-v*(reverse.get(1,0)%2)+4*(reverse.get(2,0)+a))%8
                assert cubic==(-u+(b-1)*v+4*b*(1+a))%8
    y=Fraction(2,3)
    assert [i for i in range(1,9) if (i-Fraction(1,2))*y<=5*i//8]==[2,5,8]
    print('Swan five: four exact norm polynomials, 32 cubic phases, three weak equality indices')


def seventh():
    # H(1+T^j) and the residual correction from the general Eisenstein shape.
    for bits in product(range(2),repeat=7):
        p=[1,*bits]
        q=p[:4]+[0]*4
        g=[0]*8
        for k in range(4,8):
            g[k]=(p[k]+sum(q[i]*g[k-i] for i in range(1,4)))%2
        # power sums for the inverse roots of the low polynomial
        ps=[0]*8
        for k in range(1,8):
            ps[k]=(k*q[k]+sum(q[i]*ps[k-i] for i in range(1,k)))%2
        left=sum((k+1)*g[k]*p[7-k] for k in range(4,8))
        right=sum(ps[k]*p[7-k] for k in range(1,8))
        assert (left-right)%2==0
    print('Swan seven: all 128 high-coefficient sign cancellations')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable Python assertions')
    third()
    fifth()
    seventh()

