"""Exact finite checks for two odd inductions. Python standard library only."""
from collections import Counter
from itertools import product
from math import gcd

def require(p):
    if not p:
        raise ArithmeticError("finite verification failed")

def check_orbits():
    # Work additively in Z/35. Test every stabilizer allowed by rank.
    pairs = 0
    for r in (1, 2, 3, 4, 8):
        for u in range(1, r+1):
            if r % u:
                continue
            require(gcd(35, u) == 1)
            cycles = {d: list(range(0, 35, 35//d)) for d in (5, 7)}
            for d, e, z in product((5, 7), (5, 7), range(35)):
                n = sum(u*(a-b-z) % 35 == 0 for a in cycles[d] for b in cycles[e])
                want = (d if z in cycles[d] else 0) if d == e else 1
                require(n == want)
                pairs += 1
            pile = Counter((a+b) % 35 for a in cycles[5] for b in cycles[7])
            require(pile == Counter(range(35)))
    require(7*5 < 7**2)
    print(f"PASS {pairs} twist correlations, including all possible stabilizer orders.")

def check_powers():
    # Exponents encode phase exactly. The two factors can have different
    # unramified exponents before comparison.
    trials = 0
    for m in (4, 8, 16, 35, 80, 112):
        size = m*35
        for x in range(m):
            for k5, k7 in product(range(5), range(7)):
                powers = []
                for d, k in [(5, k5), (7, k7)]:
                    s = sum(35*x + (a+b)*k*(size//d)
                            for a in range(d) for b in range(d))
                    require((s-35*x*d*d) % size == 0)
                    powers.append(s)
                require((2*powers[0]-powers[1]) % size == 35*x)
                trials += 1
    # For each pair of fourth roots check that its negative is detectable.
    for j in range(4):
        require((2*j - 2*(j+2)) % 4 == 0)
        require(all((e*j-e*(j+2)) % 4 != 0 for e in [25, 49]))
    print(f"PASS {trials} phase recoveries with independent twist exponents.")
    print("PASS all four quartic phases separate from their negatives by either odd power.")

def local_translation(n, modulus):
    # Units modulo u^6 over the binary field of degree n.
    q = 1 << n
    def mult(x, y):
        s = 0
        while y:
            if y & 1:
                s ^= x
            x <<= 1
            if x & q:
                x ^= modulus
            y >>= 1
        return s
    tab = [[mult(x, y) for y in range(q)] for x in range(q)]
    require(all(set(tab[x]) == set(range(q)) for x in range(1, q)))
    def mul(x, y):
        z = [0]*6
        for i, a in enumerate(x):
            for j, b in enumerate(y[:6-i]):
                z[i+j] ^= tab[a][b]
        return tuple(z)
    one = (1,0,0,0,0,0)
    var = (0,1,0,0,0,0)
    def power(x, e):
        p = one
        for _ in range(e):
            p = mul(p,x)
        return p
    def norm(x):
        p = one
        for _ in range(n):
            p = mul(p,x)
            x = tuple(tab[a][a] for a in x)
        require(set(p) <= {0, 1})
        return p
    def line(b, w, j):
        v = power(w, j)
        return (1,) + tuple(tab[b][a] for a in v[1:])
    coords = {}
    for h, k, l in product(range(8),range(2),range(2)):
        unit = mul(mul(power(line(1,var,1), h),power(line(1,var,3), k)),power(line(1,var,5),l))
        coords[unit] = (h,k,l)
    require(len(coords) == 32)
    # A character (h,k) sends g1,g3,g5 to zeta8^h,(-1)^k,-1.
    fixes = {(h,k): [] for h,k in product(range(8),range(2))}
    for d in range(1,q):
        # u/(1+d*u) = u*(1+d*u)^7 modulo u^6.
        shifted = mul(var,power(line(d,var,1),7))
        require(mul(shifted,line(d,var,1)) == var)
        changes = []
        for i, j in product(range(n), (1,3,5)):
            before = coords[norm(line(1<<i,var,j))]
            after = coords[norm(line(1<<i,shifted,j))]
            changes.append(tuple(y-x for x,y in zip(before,after)))
        for h,k in fixes:
            invariant = all((h*a+4*k*b+4*c) % 8 == 0 for a,b,c in changes)
            # Compare with the fourth power of the trace coefficient.
            d2 = tab[d][d]
            d4 = tab[d2][d2]
            d8 = tab[d4][d4]
            d16 = tab[d8][d8]
            coefficient = d ^ d16 ^ ((h//2 % 2)*d4) ^ (k*(d2 ^ d8))
            require(invariant == (h % 2 == 0 and coefficient == 0))
            if invariant:
                fixes[h,k].append(d)
    return fixes

def check_translation():
    fields = [(1,0b11),(3,0b1011),(5,0b100101)]
    results = [local_translation(n,f) for n,f in fields]
    for (n,_), fixes in zip(fields,results):
        print(f"Degree {n}, nonzero translations by character (h,k):")
        print(" ".join(f"{h},{k}={len(fixes[h,k])}" for h,k in fixes))
    binary, cubic, quintic = results
    for h in (2,6):
        for k in (0,1):
            require(not binary[h,k])
            require(2 in (cubic if k == 0 else quintic)[h,k])
            require(len((cubic if k == 0 else quintic)[h,k]) == (3 if k == 0 else 15))
    print("PASS the four additional translation symmetries at the specified generators.")

if __name__ == "__main__":
    check_orbits()
    check_powers()
    check_translation()
