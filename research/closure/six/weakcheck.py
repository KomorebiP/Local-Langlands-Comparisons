"""Exact checks for WeakSix.md.  Run python -B closure/six/weakcheck.py.

Recompute the two Haar volumes and the mask support, and evaluate the
weak boundary at k=4 over F_2[t,t^-1] on all entries through grade four.
The reduction to these symbols, and the local inputs, are written arguments.
"""
from itertools import product


def volume(k, weak):
    # A coordinate t^n E_ij has grade 8n plus the target-source weight.
    # Weak X<-Y starts at 3.  Opposite strict Y<-X starts at 4.
    # Include the extra quartic-linear symbols below each threshold.
    threshold = 3 if weak else 4
    total = 16  # 32 coordinates at self-dual volume sqrt(2) per unit ball
    for b in (0, 1):
        shift = (-1 if weak else 1)*b*(18+k)
        for i, j in product(range(4), repeat=2):
            total -= -((shift-6*i+6*j-threshold)//8)
        for h in range(1, threshold):
            if (h-shift)%2 == 0 and 2*h >= k+(not weak):
                total += 1
    return total


def masks():
    # Test a lower symbol by all upper characters, using both orders
    # of the product cocycle.  Each full source mask occurs once.
    bits = list(product((0, 1), repeat=4))
    def f(a, b):
        return sum(a[(i+3)%8]*b[i] for i in range(8))%2
    def embed(v, parity):
        return tuple(v[i//2] if i%2 == parity else 0 for i in range(8))
    even = [embed(v, 0) for v in bits]
    odd = [embed(v, 1) for v in bits]
    pairing = [[(-1)**(f(u,l)+f(l,u)) for l in even] for u in odd]
    assert len(set(map(tuple, pairing))) == 8
    assert [sum(c) for c in zip(*pairing)] == [16]+[0]*14+[16]


# Sparse 4x4 Laurent matrices, with (target, source, t-exponent) entries.
Id = {(i, i, 0) for i in range(4)}
N = {(0, 3, 0)}


def shift(X,n):
    return {(i,j,e+n) for i,j,e in X}


def mul(X,Y,*rest):
    Z = set()
    for i,j,e in X:
        for a,b,d in Y:
            if j==a:
                Z ^= {(i,b,e+d)}
    return mul(Z,*rest) if rest else Z


def trace(X):
    result=set()
    for i,j,e in X:
        if i==j:
            result ^= {e}
    return result


def unit(X,V):
    # Character of 1+V as a first-digit exponent and a trace.
    # Divide by 1+tX when the leading symbol is nonzero.
    lead = {(i,j,e) for i,j,e in V if 8*e-6*i+6*j < 4}
    bit = int(bool(lead))
    B = shift(X,1) if bit else set()
    assert all(8*e-6*i+6*j >= 4 for i,j,e in V^B)
    return bit, trace(mul(X,V^B,Id^B))


def companion(a):
    return {(1,0,0),(2,1,0),(3,2,0),(0,3,-3)} | ({(1,3,-2)} if a else set())


def tails(h):
    # All grade-h maps, before the block offset.
    atoms = [(i,j,(h+6*i-6*j)//8) for i,j in product(range(4),repeat=2)
             if (h+6*i-6*j)%8 == 0]
    assert len(atoms)==4
    return [{x for x,y in zip(atoms,b) if y} for b in product((0,1),repeat=4)]


def boundary():
    count=0
    for a in (0,1):
        A,D = companion(a),companion(1-a)
        Q = shift(D,-2)
        sums = {(s,m):[0,0,0,0] for s in (a,a+2) for m in (1-a,3-a)}
        for i,j,P,Z in product(range(2),range(2),tails(4),tails(26)):
            p = P ^ (shift(A,1) if i else set())
            z = Z ^ (shift(Id,3) if j else set())
            R,Rp = mul(Q,z),mul(z,Q)
            # Graph and surviving upper trace before merging the characters.
            tr = trace(mul(A^D,p)^mul(mul(Q,A)^mul(D,Q),z)^mul(N,p,R,Q))
            x,tx = unit(A,p^R)
            y,ty = unit(D,p^R)
            u,tu = unit(A,Rp)
            v,tv = unit(A,R)
            tr ^= tx^ty^tu^tv
            assert all(h>=0 for h in tr)
            for (s,m),freq in sums.items():
                phase = ((x+u-v)*s-y*m+2*(0 in tr))%4
                assert phase==((i^j)*(2+s-m)+2*i*j)%4
                freq[phase] += 1
                count += 1
        # Divide the integral by -s/m. Its real average is 1/2.
        for (s,m),freq in sums.items():
            r=(2+s-m)%4
            assert freq[r]-freq[(r+2)%4]==512
            assert freq[(r+1)%4]==freq[(r-1)%4]
    assert count==8192


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    J=[volume(k,True) for k in range(1,6)]
    H=[volume(k,False) for k in range(1,6)]
    assert J==[-46,-50,-51,-54,-56] and H==[27,30,30,32,33]
    for k,(j,h,forward,average) in enumerate(zip(J,H,[3,0,3,0,-3],[0,0,0,-2,-6]),1):
        # Forward overlap ratio and reverse average in twice-log2 units.
        assert j+h==-(18+k)
        assert -4*(18+k)+forward-2*j-average==18+k
    masks()
    boundary()
    print("Five opposite volume pairs, 256 mask pairings, 8192 quartic boundary evaluations.")
