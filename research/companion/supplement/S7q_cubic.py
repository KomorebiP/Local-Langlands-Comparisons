"""Q_2, all 44 octics against cubic inductions with breaks 3,4,5 upstairs.
Root phases are exponents of exp(2 pi i/8). No external libraries.
"""
from functools import lru_cache
from itertools import product
from S7_octic import labels, character
from S7_lines import tate as line_tate


def unit_values(digits):
    """Octic character values on the binary units modulo u^{8-g}."""
    out = {1:0}
    mask = (2 << len(digits))-1
    for i,d in enumerate(digits,1):
        out.update({(k^(k<<i))&mask:(v+d)%8 for k,v in out.items()})
    return out


@lru_cache(None)
def trace(g,h,reciprocal,k):
    """Integral power sums of u or of 2/u in the octic."""
    if not k:
        return 8
    if reciprocal:
        poly = {g: 2**g, 4: h*16, 8: -128}
    else:
        poly = {8-g: -2, 4: -2*h, 8: -2}
    return -sum(a * (k if k == j else trace(g,h,reciprocal,k-j))
                for j,a in poly.items() if j <= k)


def kdigits(coeff):
    """Binary digits modulo w^6, given the coefficients of 1,w,w^2."""
    return sum((v%2 + 8*((v//2)%2))<<i for i,v in enumerate(coeff))


def kproduct(a,b):
    c=[0,0,0]
    for i,j in product(range(6),repeat=2):
        if (a>>i)&(b>>j)&1:
            q,r=divmod(i+j,3)
            c[r]+=2**q
    return kdigits(c)


def kchars():
    powers={}
    for base,n in [(3,8),(9,2),(33,2)]:
        values=[1]
        for _ in range(n):
            values.append(kproduct(values[-1],base))
        assert values.pop()==1
        powers[base]=values
    indices={}
    for i,k,l in product(range(8),range(2),range(2)):
        val=kproduct(kproduct(powers[3][i],powers[9][k]),powers[33][l])
        indices[val]=(i,k,l)
    assert len(indices)==32
    for j,d,e in product(range(8),range(2),range(2)):
        b=5 if e else 4 if j%2 else 3 if d else 0
        if b:
            xi={x:(j*i+4*d*k+4*e*l)%8 for x,(i,k,l) in indices.items()}
            assert xi[(1<<b)+1]==4
            assert all(xi[x]==xi[x%(2<<b)] for x in indices)
            # Tate sum upstairs in K. psi(1/2)=i. The normalized value is in mu_8.
            counts=[0]*8
            for x in range(1,2<<b,2):
                phase=-xi[x]
                for k in range(b+1):
                    if (x>>k)&1 and (k-b)%3==0:
                        phase+=12//(2**((b-k)//3))
                counts[phase%8]+=1
            sums=[counts[t]-counts[t+4] for t in range(4)]
            if b%2:
                assert sorted(map(abs,sums))==[0,0,0,2**((b+1)//2)]
            else:
                assert sorted(map(abs,sums))==[0,0,4,4]
                assert sums[0]*sums[1]==sums[1]*sums[2]==sums[2]*sums[3]==sums[3]*sums[0]==0
            yield b,(j,d,e),xi


@lru_cache(None)
def norm_cubic(g,h,i):
    """N_{M/K}(1+p^i) modulo w^6 for p=u^3/w, w^3=2."""
    coeff = [1,0,0]
    elementary = [1]
    for r in range(1,9):
        val = sum((-1)**(d-1)*elementary[r-d]*trace(g,h,False,3*i*d)
                  for d in range(1,r+1))
        assert val%r == 0
        elementary.append(val//r)
        a,b = divmod(-i*r,3)
        assert elementary[r] % (2**(-a)) == 0
        coeff[b] += elementary[r] // (2**(-a))
    return kdigits(coeff)


def mul(a,b):
    """Carryless product."""
    c=0
    while b:
        if b&1:
            c ^= a
        b >>= 1
        a <<= 1
    return c


def power(a,k,mask):
    v=1
    for _ in range(k):
        v=mul(v,a)&mask
    return v


def norm_octic(g,h,i):
    """N_{M/L}(1+p^i) modulo u^{8-g}, using p^3=uA."""
    A=1^(1<<g)^(h<<4)
    s=1 if i%3 else 3
    mask=(1<<(8-g))-1
    return power(1^power(2*A,i//s,mask),s,mask)


@lru_cache(None)
def carry(g,h,N):
    """Compute 2 = p^24/A^9 modulo p^N using N<=38."""
    if N<=24:
        return 0
    mask=(1<<(N-24))-1
    u=0
    for _ in range(N):
        A=1^power(u,g,mask)^(h*power(u,4,mask))
        inv=power(A,15,mask)
        u=(inv<<3)&mask
    assert A==1^power(u,g,mask)^(h*power(u,4,mask))
    assert mul(A,inv)&mask==1
    return power(inv,9,mask)<<24


def additive(g,h,b,i):
    """Exponent of psi_M(p^{i-8b}), with psi(1/2)=i."""
    if (8*b-i)%3:
        return 0
    k=(8*b-i)//3
    v=12*trace(g,h,True,9*k)
    assert v%(2**(8*k)) == 0
    return v//(2**(8*k))%8


def evaluate(label,b,xi):
    g,h,j,l,r=label
    N=8*b+1-3*g
    A=(1^(1<<g)^(h<<4))%(1<<(8-g))
    lam=unit_values(character(g,j,l,r)[1:])
    digits=[0]+[(lam[norm_octic(g,h,i)]+xi[norm_cubic(g,h,i)])%8
                for i in range(1,N)]
    assert digits[-1]==4
    s=N//2
    add=[additive(g,h,b,i) for i in range(N)]
    assert add[-1]==4 and all(a%4==0 for a in add[s:])
    v=[]
    for i in range(s):
        j0=N-1-i
        assert digits[j0] in (0,4)
        v.append(((digits[j0]-sum(x*add[j0+k] for k,x in enumerate(v)))//4)%2)
    assert v[0]==1
    target=sum(bit<<i for i,bit in enumerate(v))
    phase=b*lam[A]+sum(a*x for a,x in zip(add,v))
    x=1
    for i in range(1,N):
        if ((x^target)>>i)&1:
            phase-=digits[i]
            a=x<<i
            x=(x^a^mul(carry(g,h,N),x&a))%(1<<N)
    assert x==target
    return phase%8


if __name__=='__main__':
    count={3:0,4:0,5:0}
    tests=list(kchars())
    for a in labels():
        for b,params,xi in tests:
            val=evaluate(a,b,xi)
            target=3*line_tate(a,1,1)%8 if b==3 else 0
            assert val==target,(a,b,params,val,target)
            count[b]+=1
    assert count=={3:176,4:352,5:704}
    print('Verified',count,'Tate sums.')
