"""All-24 matrix check. Integer determinant polynomials at t=2 over Z[omega]."""
from fractions import Fraction
from itertools import product
from collections import Counter

# Integers encode 0, 1, w, w^2 in the residue field F_4.
def mul(x,y):
    z=(0,1,2,3)
    return 0 if not x or not y else z[1+(x+y-2)%3]

def square(x):return mul(x,x)
def trace(x):return x^square(x)

# Rational pairs give coefficients on 1,w, with w^2+w+1=0.
zero=(Fraction(0),Fraction(0))
one=(Fraction(1),Fraction(0))
lift=[zero,one,(Fraction(0),Fraction(1)),(Fraction(-1),Fraction(-1))]
def add(*args):return tuple(sum(v) for v in zip(*args))
def scale(k,x):return tuple(k*v for v in x)
def prod(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]-x[1]*y[1])
def residue(x):
    assert all(v.denominator==1 for v in x)
    return int(x[0]%2)+2*int(x[1]%2)
def matrix(A,B):
    return [[add(*(prod(x,y) for x,y in zip(row,col))) for col in zip(*B)] for row in A]

def coeffs(a,c):
    # u^-1 has polynomial X^4+[a]X^3+X-1/2. Compute the
    # characteristic coefficients of [c]u^-3 via the powers of its matrix.
    U=[[zero,zero,zero,scale(Fraction(1,2),one)],
       [one,zero,zero,scale(-1,one)],
       [zero,one,zero,zero],
       [zero,zero,one,scale(-1,lift[a])]]
    B=[[prod(lift[c],x) for x in row] for row in matrix(matrix(U,U),U)]
    X=[[one if i==j else zero for j in range(4)] for i in range(4)]
    tr=[None]
    co=[one]
    for n in range(1,5):
        X=matrix(B,X)
        tr.append(add(*(X[i][i] for i in range(4))))
        co.append(scale(Fraction(-1,n),add(*(prod(co[n-i],tr[i]) for i in range(1,n+1)))))
    return [residue(scale(2**(n-1),co[n])) for n in range(1,5)]

def evaluate(A,C,a,c):
    # t^3 P_(A,C)(B_(a,c)), keeping digits through degree two in u.
    h1,h2,h3,h4=coeffs(A,C)
    z0=c^h4
    z1=mul(a,c)^mul(h3,c)
    z2=mul(h3,mul(a,c))^mul(h2,square(c))
    return z0,mul(z1,square(z0)),mul(z2,square(z0))

def unit_char(a,c,ex,ey):
    # ell evaluated in exponents on i.
    return [0,ex,ey,(ex+ey+2*trace(mul(2,mul(a,c))))%4]

def verify():
    count=Counter()
    for c,a in product((2,3),range(4)):
        for x,y in product(range(4), repeat=2):
            if x%2!=trace(mul(a,c)) or y%2!=trace(mul(square(2),mul(a,c))):continue
            ell=unit_char(a,c,x,y)
            for b in (0,1):
                h,L,Z=evaluate(b,1,a,c)
                g,M,V=evaluate(a,c,b,1)
                assert h==g==square(c)
                r=trace(M)
                s=trace(V)^mul(M,square(M))
                assert r==trace(mul(c,a^b))
                for m in (b,b+2):
                    actual=(-ell[L]+2*trace(mul(mul(a,c),Z))+m*r+2*b*s)%4
                    formula=(-ell[mul(square(c),a^b)]+m*r+2*b*int(a!=b))%4
                    cases={0:[0,2+m-ell[square(c)]],
                           1:[m-ell[square(c)],0],
                           c:[m-ell[1],2-ell[c]],
                           square(c):[-ell[c],2+m-ell[1]]}
                    assert actual==formula==cases[a][b]%4
                    for xi in range(3):
                        # Twelfth roots; the center-fixed shift is trivial.
                        u=4*(-xi*(h-1))+3*actual
                        v=4*xi*(c-1)+3*formula
                        assert (u-v)%12==0
                        count[c]+=1
    assert count=={2:192,3:192}
    print("Family-test pairs per choice of c:",dict(count))

if __name__=="__main__":
    verify()
