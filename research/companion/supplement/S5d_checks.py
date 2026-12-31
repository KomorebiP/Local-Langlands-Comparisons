"""Finite checks for S5-deep.md. Python standard library only."""
from fractions import Fraction as Q
from itertools import permutations, product
from collections import Counter
from math import ceil, floor
import json

def require(x):
    if not x:
        raise ValueError('S5-deep finite check failed')

def shifts():
    data = {}
    for y, r in [(Q(2,3),3),(Q(3,4),4),(Q(1),4),(Q(5,4),4)]:
        bound = Q(5,8)
        weak = [(Q(j) - Q(1,2))*y - floor(j*bound) for j in range(1,9)]
        reverse = [j for j in range(2,9) if (j-1)*y <= floor(j*bound)]
        forward = [i for i in range(1,r+1) if ceil(i*y) - i*bound <= bound]
        require(min(weak) >= 0)
        if y == Q(2,3):
            require([i+1 for i,d in enumerate(weak) if d == 0] == [2,5,8])
        else:
            require(min(weak)>0)
            require(min(ceil(i*y) - i*bound for i in range(1,r+1)) > bound/2)
            require(reverse == ([2,5] if y < 1 else [2] if y==1 else []))
            require(forward == ([1,4] if y < 1 else [1] if y==1 else []))
        data[str(y)] = [list(map(str,weak)),forward,reverse]
    return data

def count(a,b):
    support = {0,1}|({2} if a else set())|({4} if b else set())
    result = Counter()
    for p in permutations(range(5)):
        digits = [(j-i)%5 for i,j in enumerate(p)]
        if set(digits)<=support:
            result[sum(digits)//5]+=1
    require(result[0] == 1 and result[1]%2 == 1-b and result[2]%2 == (a+b+a*b)%2)
    return [result[i] for i in range(3)]

def powers(a,b):
    # Newton sums for roots of x^8+a*x^7+b*x^6+x-t^-1 evaluated at t^-1 = 0, 1
    values=[]
    for T in (0,1):
        c=[1,a,b,0,0,0,0,1,-T]
        p=[8]
        for j in range(1,11):
            p.append(-sum(c[i]*p[j-i] for i in range(1,min(j,9))) - (j*c[j] if j<=8 else 0))
        require((p[5]**2-p[10])%2==0)
        require(p[5]%2==a)
        values.append((p[5]**2-p[10])//2)
    require((values[1]-values[0])%2==(a+b)%2)
    return values

def run():
    rows=[]
    for a,b in product(range(2), repeat=2):
        for j in range(a,8,2):  # exponents of exp(2*pi*i/8)
            p,m=[(-j + v*(b-1) + 4*b*(1+a))%8 for v in (2,6)]
            require((p-m)%8==4*(1-b))
            require(p%2==a)
            require((-p + 2*(b-1) + 4*b*(1+a))%8==j)
            rows.append([a,b,j,p,m])
    require(len(set(tuple(r[-2:]) for r in rows))==16)
    return dict(shifts=shifts(),determinant_counts=[count(a,b) for a,b in product(range(2), repeat=2)],
                newton=[powers(a,b) for a,b in product(range(2), repeat=2)],
                columns=['a','b','u8','ratio_plus8','ratio_minus8'],rows=rows)

if __name__=='__main__':
    print(json.dumps(run(),indent=2))
