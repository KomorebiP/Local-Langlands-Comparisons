"""Checks for S6p-upper-matrix, using rational matrices and the chain t=2."""
from fractions import Fraction
from itertools import product
from collections import Counter


def mul(A, B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]


def add(*args):
    return [[sum(c) for c in zip(*rows)] for rows in zip(*args)]


def scale(s, A):
    return [[s*a for a in row] for row in A]


def shift(k, mask=255):
    return [[Fraction(2)**((j+k)//8) if ((j+k)%8==i and (mask>>j)&1)
             else 0 for j in range(8)] for i in range(8)]


I = shift(0)


def trace(A):
    return sum(A[i][i] for i in range(8))


def char_digits(A):
    # Characteristic coefficients from the integral Newton identities in Q.
    B = I
    powers = [None]
    cs = [1]
    for i in range(1,5):
        B = mul(A,B)
        powers.append(trace(B))
        cs.append(-sum(cs[i-k]*powers[k] for k in range(1,i+1))/i)
    out = [2**(3*i//4)*cs[i] for i in range(2,5)]
    assert all(x.denominator==1 for x in out)
    return tuple(int(x)%2 for x in out)


def symbol(A, k):
    digits = 0
    for j in range(8):
        for i in range(8):
            y = A[i][j]/Fraction(2)**((k+j-i+7)//8)
            assert y.denominator == 1
        digits += (int(A[(j+k)%8][j]/Fraction(2)**((j+k)//8))%2)<<j
    return digits


def main():
    counts = Counter()
    for r in (1,3,5):
        for a,b,c in product(range(1+(r<5)), range(1+(r>=3)), range(1+(r==5))):
            gamma = add(shift(-6),shift(-4,3*a))
            Z = add(shift(-r,3),shift(1-r,b),shift(2-r,c))
            B = add(gamma,Z)
            d = char_digits(B)
            assert d == (b*(r==3),b*(r==5),0)
            if r==5:
                B2 = mul(B,B)
                D = add(scale(8,mul(B2,B2)),scale(-1,I))
                D2 = mul(D,D)
                Y = add(scale(2,B),scale(-2,D),scale(-1,D2))
                assert symbol(Y,3) == 255*b
                # (1+D)^(-2) through degree three.
                R = add(I,scale(-2,D),scale(3,D2),scale(-4,mul(D,D2)))
                X = mul(R,Y)
                h = int(trace(mul(B,X))%2)
                assert trace(mul(B,X))%2 == b*c == h
                print("r5", b,c, "digits",d, "symbol",symbol(X,3),
                      "trace correction",h)
            else:
                h1 = trace(mul(Z,scale(2,gamma)))%2
                h2 = trace(mul(B,scale(2,Z)))%2
                assert h1==h2==b
                print("r",r,"a,b",a,b,"digits",d, "trace corrections",h1,h2)
            counts[r]+=4 if r==5 else 2
    assert counts=={1:4,3:8,5:16}
    print("torsion one counts", dict(counts))
    for j in range(1,9):
        assert j-1>=3*j//4
    for i in range(1,5):
        assert i+1-3*i/4>3/4
    print("upper shift bounds verified")


if __name__=="__main__":
    main()
