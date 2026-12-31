"""Exhaustive finite check for RankChange.tex over the binary Laurent field.

Run python -B closure/six/rankcheck.py. Integers encode polynomials as bits.
For 0 < v < n <= 15, gcd(n,v) = 1, enumerate all M_0 of degree < ceil(v/2)
and constant 1. Choose 1 <= e <= v and ne-vh=1. No high separating digit
x^N affects the computations, which need M only through degree v.

Check strict character transport on every strict unit modulo x^(v+1),
the even middle sign, both field arguments and the pair correction for every
ordered pair of models with strictly increasing slope. The trace calculation
uses a matrix diagonal. The pair calculation uses Laurent polynomials,
independently of the residue proof. We do not check representation-theoretic
inputs.
"""
from collections import Counter
from functools import lru_cache
from math import gcd

BOUND = 15
MASK = (1 << BOUND) - 1


def mul(f, g):
    out = 0
    while g:
        bit = g & -g
        out ^= f << (bit.bit_length()-1)
        g ^= bit
    return out & MASK


@lru_cache(None)
def inverse(g):
    assert g & 1
    out = 1
    for j in range(1, BOUND):
        out |= mul(g, out) & (1 << j)
    assert mul(g, out) == 1
    return out


@lru_cache(None)
def dlog(g):
    # x g'/g. Only the odd powers survive x d/dx.
    return mul(g & sum(1 << i for i in range(1, BOUND, 2)), inverse(g))


def constant_trace(d, twist, power, B, v):
    """Bits j=0,...,v of [q^0] Tr(beta*x^j) for q=x^d M^twist.

    For each column x^i of the multiplication matrix, eliminate the
    expansion in x^p q^s, 0<=p<d, by increasing order up to i. Each
    basis monomial is monic at order p+ds. Only the final bit contributes
    to the q^0 diagonal. All computations are relative to order i-v.
    """
    bits = 0
    for i in range(d):
        for j in range(v+1):
            f = B << j
            for h in range(j, v):
                if (f >> h) & 1:
                    s = (i-v+h)//d
                    f ^= power(s*twist) << h
            assert not f & ((1 << v)-1)
            bits ^= ((f >> v) & 1) << j
    # Independent check against the residue expression, including
    # even-degree extensions with a high separating digit.
    res = mul(B, (d & 1) ^ dlog(power(twist)))
    assert all(((bits >> j) & 1) == ((res >> (v-j)) & 1) for j in range(v+1))
    return bits


class Line:
    def __init__(self, n, v, M):
        self.n, self.v, self.a = n, v, n-v
        self.e = pow(n, -1, v) if v>1 else 1
        h = (n*self.e-1)//v
        assert n*self.e-v*h == 1
        self.twist = self.e-h
        self.mask = (1 << (v+1))-1
        self.M = M
        self.powers = {0:1, 1:M, -1:inverse(M)}
        self.B = self.power(self.e)
        self.t = constant_trace(n, -h, self.power, self.B, v)
        self.u = constant_trace(self.a, self.twist, self.power, self.B, v)
        assert (self.t & 1) == (self.u & 1)
        self.oldpoly = self.polynomial(n,-h)
        self.poly = self.polynomial(self.a,self.twist)
        # A second check on the trace of beta from the subleading coefficient.
        assert ((v,self.a-1) in self.poly) == bool(self.u & 1)

    def power(self, j):
        if j not in self.powers:
            k = j//2
            self.powers[j] = mul(self.power(k), self.power(j-k))
        return self.powers[j]

    def polynomial(self,a,twist):
        """Terms (q,i) of u^v P'_beta(Z) of weight aq-vi <= v.

        Reduce u^v beta^a=M successively in the basis beta^i (0<=i<a)
        over the u-field. At each weight exactly one such monomial can
        occur, by gcd(a,v)=1. Higher weights cannot affect earlier ones.
        Also run in the original coordinates, replacing (u,a) by (t,n).
        """
        v = self.v
        assert a*self.e+v*twist==1
        terms = [(v,a)]
        f = self.M
        for j in range(v+1):
            if (f >> j) & 1:
                i = next(i for i in range(a) if (j+v*i)%a == 0)
                q = (j+v*i)//a
                terms.append((q,i))
                f ^= self.power(twist*q+self.e*i) << j
        assert (0,0) in terms and not f & self.mask
        return terms

    def correction(self, g):
        # Return the exponent in F_2 of the sign C_beta(g).
        assert g & 1
        return (mul(self.B,dlog(g)) >> self.v) & 1

    def evaluate(self, terms, dq=0, di=0, old=False):
        # Evaluate each u^(q+dq) Z^(i+di) on this field, at Z=beta.
        f = 0
        a,twist = (self.n,self.twist-self.e) if old else (self.a,self.twist)
        for q,i in terms:
            q += dq
            i += di
            j = a*q-self.v*i
            assert j >= 0
            if j <= self.v:
                f ^= self.power(twist*q+self.e*i) << j
        return f & self.mask


def main():
    lines = []
    strict, middle, pairs = Counter(), Counter(), Counter()
    for n in range(2,BOUND+1):
        for v in range(1,n):
            if gcd(n,v) != 1:
                continue
            l = v//2+1
            for M in range(1,1 << ((v+1)//2),2):
                X = Line(n,v,M)
                lines.append(X)
                for z in range(0,1 << (v+1),1 << l):
                    old = (X.t & z).bit_count()%2
                    new = (X.u & z).bit_count()%2
                    corr = X.correction(1^z)
                    assert old ^ corr == new, (n,v,M,z)
                    strict[corr] += 1
                if v%2 == 0:
                    j = v//2
                    # eta is the scalar at 1+x^j divided by the trace sign.
                    ratio = X.correction(1 | (1 << j)) ^ (((X.t ^ X.u) >> j) & 1)
                    assert ratio == j%2, (n,v,M)
                    middle[ratio] += 1

    for X in lines:
        for Y in lines:
            if X.v*Y.n >= Y.v*X.n:
                continue
            # Write a,v for X and c,w for Y.  If aq-vi <= v, then
            # cq-wi <= cv/a < w.  If c(q-v)+w(a-i) <= w and i<a,
            # aq-vi <= aw/c - (a-i)(aw/c-v) <= v.
            # Hence each truncated relation retains every relevant term.
            g = X.evaluate(Y.poly)
            h = Y.evaluate(X.poly,-X.v,-X.a)
            # The same precision bounds hold with (n,r) in place of (a,c).
            # t^w P_delta(0)=1 mod t and ord_x(t)>v on the first line.
            assert g == X.evaluate(Y.oldpoly,old=True)
            assert h == Y.evaluate(X.oldpoly,-X.v,-X.n,old=True)
            left, right = X.correction(g), Y.correction(h)
            expected = Y.v & X.u & 1
            assert left ^ right == expected, (X.n,X.v,X.M,Y.n,Y.v,Y.M,g,h)
            pairs[left,right] += 1
    assert len(lines)==629 and sum(strict.values())==39802
    assert len(strict)==len(middle)==2 and sum(middle.values())==191
    assert sum(pairs.values())==187870 and len(pairs)==4
    print(f"{len(lines)} models, {sum(strict.values())} strict units, "
          f"{sum(middle.values())} even middle signs, {sum(pairs.values())} unequal-slope pairs.")
    print("Strict exponents",dict(strict),"middle exponents",dict(middle),
          "pair correction exponents",dict(pairs))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    main()
