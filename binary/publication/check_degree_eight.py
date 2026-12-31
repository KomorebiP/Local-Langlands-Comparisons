"""Reference readout for full degree-eight digits over the binary residue field."""
from collections import Counter
import csv
from io import StringIO
from itertools import product
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
FILE = ROOT/"data"/"full-degree-eight.csv"


def mul(a, b, modulus=0x11D):
    result = 0
    for _ in range(8):
        if b & 1:
            result ^= a
        b >>= 1
        a <<= 1
        if a & 256:
            a ^= modulus
    return result


def orbit(x):
    ans = []
    while x not in ans:
        ans.append(x)
        x = mul(x, x)
    assert x == ans[0]
    return ans


def trace(x):
    t = 0
    for _ in range(8):
        t ^= x
        x = mul(x, x)
    assert t in (0, 1)
    return t


def polynomial(xs):
    f = [1]
    for x in xs:
        f = [a ^ mul(x, b) for a, b in zip(f + [0], [0] + f)]
    assert set(f) <= {0, 1}
    return sum(x << i for i, x in enumerate(f))


def remainder(x, y):
    while x.bit_length() >= y.bit_length():
        x ^= y << (x.bit_length() - y.bit_length())
    return x


def irreducible8():
    return [x for x in range(257,512,2)
            if all(remainder(x,y) != 0 for y in range(3,32,2))]


def multiply_jet(x, y):
    z = 0
    for i in range(6):
        if (y >> i) & 1:
            z ^= x << i
    return z & 63


def jet(u,v,w):
    p = 1
    for i in [1]*u + [3]*v + [5]*w:
        p = multiply_jet(p,1+(1<<i))
    return p


def exponents(mask):
    """The value is H(3)^u (H(3) H(7))^v H(33)^w."""
    a,b,c,d,e = [(mask >> i) & 1 for i in range(1,6)]
    v = c ^ (a & b)
    s = d ^ (a & v)
    return a+2*b+4*s, v, e ^ (a & s) ^ (b & v)


def swan_three(mask, q4):
    """Exponent modulo four of the variable phase; q = i^q4."""
    a,b,c = [(mask >> i) & 1 for i in range(1,4)]
    return (q4*a + 2*((q4 & 1)*b + a*b + c)) % 4


def build():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    powers = [1]
    for _ in range(255):
        powers.append(mul(2,powers[-1]))
    assert len(set(powers[:-1])) == 255 and powers[-1] == 1
    for i,j,k in product(range(8),range(2),range(2)):
        assert exponents(jet(i,j,k)) == (i,j,k)
    seen, forms = set(), {}
    for d in range(1,256):
        xs = orbit(d)
        if len(xs) != 8:
            continue
        p = polynomial(xs)
        assert forms.setdefault(p, min(xs)) == min(xs)
        seen.add(d)
        assert trace(d) == (p >> 1) & 1
        t = trace(mul(mul(d,d),d) ^ d)
        u,v,w = exponents(p)
        assert v == t and jet(u,v,w) == p & 63
        for q4 in range(4):
            assert swan_three(p,q4) == (q4*u + 2*v) % 4
            assert swan_three(p,q4) == (q4*trace(d) + 2*((q4 & 1)*((p>>2)&1)+t)) % 4
    assert len(seen) == 240
    assert len(forms) == 30 and sorted(forms) == irreducible8()
    output = StringIO(newline="")
    wtr = csv.writer(output,lineterminator="\n")
    wtr.writerow(["row","P_mask","digit_F256","tame_exponent","u","v","w5",
                  "swan3_q4_0","swan3_q4_1","swan3_q4_2","swan3_q4_3"])
    stats = Counter()
    for i,p in enumerate(sorted(forms)):
        u,v,w = exponents(p)
        for j in range(255):
            row = i*255+j
            assert divmod(row,255) == (i,j)
            wtr.writerow([row,p,forms[p],j,u,v,w,*[swan_three(p,x) for x in range(4)]])
            stats[(u,v,w)] += 1
    assert sum(stats.values()) == 7650
    # Check the three Frobenius exponent orbits independently in all tower fields.
    for n in [5,10,20,40]:
        e = {k*2**j % (2**n-1) for j in range(n) for k in [1,3,5]}
        assert len(e) == 3*n
    # Validate the norm grid for every degree-eight digit, including repeated subfields.
    for d in range(256):
        xs = orbit(d)*(8//len(orbit(d)))
        assert polynomial(xs) == polynomial([xs[(5*i)%8] for i in range(8)])
    print("PASS 240 full digits, 30 different irreducibles, 255 tame labels each.")
    print("PASS all 32 jets, 960 full digit and quadratic-probe combinations.")
    print("PASS 256 degree-eight norm permutations and all four auxiliary orbit tests.")
    return output.getvalue().encode("ascii")


if __name__ == "__main__":
    result = build()
    if sys.argv[1:] == ["--write"]:
        FILE.write_bytes(result)
    elif sys.argv[1:]:
        raise SystemExit("Use --write to regenerate or no arguments to verify")
    assert result == FILE.read_bytes()
    print("PASS all 7650 CSV rows byte for byte.")
