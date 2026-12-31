"""Exact chain arithmetic for the torsion-one split models in S4-types.

Symbols are sums of homogeneous endomorphisms of the period-eight chain.
A homogeneous component is a bit vector indexed by its source. The
characteristic polynomials below are computed independently over Z[t^-1].
"""
import json
from itertools import product
from collections import defaultdict
from math import comb

if not __debug__:
    raise RuntimeError("This check requires Python assertions")


def add(*args):
    ans = defaultdict(int)
    for a in args:
        for j, mask in a.items():
            ans[j] ^= mask
    return {j: v for j, v in ans.items() if v}


def mul(*args):
    z = {0:255}
    for other in args:
        a = defaultdict(int)
        for i, x in z.items():
            for j, y in other.items():
                for s in range(8):
                    if (y >> s) & (x >> ((s+j) % 8)) & 1:
                        a[i+j] ^= 1 << s
        z = {j: v for j, v in a.items() if v}
    return z


def power(x, n):
    return mul(*([x]*n))


def inverse(x):
    j = min(x)
    assert x[j] == 255
    y = {-j:255}
    for i in range(1, 6):
        err = mul(x, y).get(i, 0)
        if err:
            y = add(y, mul({-j:255}, {i:err}))
    assert all(mul(x, y).get(i, 0) == (255 if i==0 else 0)
               for i in range(6))
    return y


def trace(x):
    assert all(i > -8 for i in x)
    return x.get(0,0).bit_count() % 2


def digits(x, i, j):
    return [x.get(t,0) for t in range(i,j+1)]


def poly(beta):
    choices = []
    for j in range(8):
        choices.append([0]+[i for i,x in beta.items() if (x>>j)&1])
    out = defaultdict(int)
    for sel in product(*choices):
        targets = [(i+s)%8 for i,s in enumerate(sel)]
        if len(set(targets)) != 8:
            continue
        parity = sum(x>y for i,x in enumerate(targets) for y in targets[i+1:])
        degree = sel.count(0)
        out[(degree,-sum(sel)//8)] += (-1)**(parity+degree)
    return {k:v for k,v in out.items() if v}


def expected(name):
    out = {(8-2*i,i):(-1)**i * comb(4,i) for i in range(5)}
    if name == 'C':
        # (R^2-t^-1 X)^2 - t^-1 X^2 R
        for i in range(3):
            out[(5-2*i,i+1)] = -2*(-1)**i * comb(2,i)
        out[(2,2)] = 2
        out[(4,1)] = -1
    else:
        out[{'A0':(1,3),'A1':(3,2),'B':(3,1)}[name]] = -1
    return out


def check():
    I, t = mul(), {8:255}
    models = {'A0':{-4:255,-3:15},'A1':{-4:255,-3:15,-2:1},
              'B':{-4:255,-1:15},'C':{-4:255,-2:15,-1:3}}
    ans = {}
    for name, b in models.items():
        assert poly(b) == expected(name)
        rho = add(mul(t,b,b),I)
        j = {'A0':1,'A1':1,'B':3,'C':2}[name]
        assert min(rho)==j and rho[j]==255
        z = ans[name] = {'rho':digits(rho,1,4)}
        if name.startswith('A'):
            assert trace(mul(b,rho,rho)) == int(name[-1])
            assert trace(mul(b,power(rho,3))) == 1
            assert trace(mul(b,power(rho,4))) == 0
            g = add(mul(b,power(rho,4)),I)
            z['g'] = digits(g,1,4)
            if name=='A0':
                assert z['rho']==z['g']==[255,8,0,0]
            else:
                assert z['g']==[0,255,149,12] and trace(mul(b,g))==1
            # First translation correction at P.
            inc = mul(t,b,power(inverse(rho),2))
            assert inc[2]==255 and trace(mul(b,inc))==0
        else:
            assert not trace(mul(b,rho)) and not trace(mul(b,rho,rho))
        if name=='B':
            assert not trace(mul({-8:255},rho,rho))
            assert not trace(mul(b,add(mul(power(b,3),power(rho,4)),I)))
        if name=='C':
            tau = add(power(rho,2),mul(t,b))
            assert digits(tau,5,7)==[255,34,143]
            x = [{1:17<<i} for i in range(4)]
            masks = []
            for i,a in enumerate(x):
                y = x[(i+1)%4]
                defect = add(mul(tau,a,inverse(tau)),y)
                assert min(defect)>=2 and not trace(mul(b,defect,y))
                masks.append(digits(defect,2,3))
                assert trace(mul(b,y,a))==1 and not trace(mul(b,a,y))
            assert masks==[[34,160],[0,81],[68,168],[0,80]]
            z['rotation'] = masks
            g = mul(power(b,5),power(tau,4))
            Q = mul(*(add(I,a) for a in x))
            correction = add(mul(g,inverse(Q)),I)
            unit = add(mul(t,rho,power(inverse(tau),2)),I)
            z['correction'],z['unit']=digits(correction,1,4),digits(unit,1,4)
            assert z['correction']==[0,85,110,136]
            assert z['unit']==[0,255,51,243]
            assert not trace(mul(b,correction)) and not trace(mul(b,unit))
            assert not trace(mul(b,add(*x)))
    return ans


if __name__ == '__main__':
    print(json.dumps(check(),indent=2))
