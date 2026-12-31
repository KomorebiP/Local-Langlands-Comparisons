"""Binary Tate sums for Swan-five octics against the nonsymmetric quartics.
Integer bit j represents the coefficient of the j-th power in a series over F2.
Standard-library only. Exponents in phase operations are modulo eight.
"""
from itertools import product
import json

def check(ok, msg):
    if not ok:
        raise ValueError(msg)

def times(x, y, n):
    z = 0
    while y:
        if y & 1:
            z ^= x
        x <<= 1
        y >>= 1
    return z & ((1 << n)-1)

def inverse(x, n):
    check(x & 1, "unit pivot")
    y=1
    for i in range(1,n):
        y |= times(x,y,i+1) & (1<<i)
    return y

def coordinates(p,e,m):
    """Columns of 1+pi^j over the p-series ring modulo p^m."""
    n=e*m
    basis=[]
    t=1
    for _ in range(m):
        for i in range(e):
            basis.append(t<<i)
        t=times(t,p,n)
    def to_base(x):
        z=[0]*e
        for i,q in enumerate(basis):
            if (x>>i)&1:
                x ^= q
                z[i%e] ^= 1<<(i//e)
        check(x%(1<<n)==0, "series division")
        return z
    def norm(j):
        # The reduction mod p is triangular unipotent.
        rows=[to_base(((1<<j)|1)<<i) for i in range(e)]
        r=1
        for i in range(e):
            r=times(r,rows[i][i],m)
            d=inverse(rows[i][i],m)
            for k in range(i+1,e):
                t=times(rows[k][i],d,m)
                for l in range(i,e):
                    rows[k][l] ^= times(rows[i][l],t,m)
        return r
    return norm

def field(g,n=48):
    def mul(x,y): return times(x,y,n)
    u=0
    for i in range(n):
        if g==1:
            # pi=y and pi^4 = u + u^2 y /(1+u)
            y=2
            u=16 ^ mul(mul(y,mul(u,u)),inverse(1^u,n))
        else:
            u3=mul(u,mul(u,u))
            y=4 ^ u ^ u3 ^ mul(4,u3)
            u=mul(mul(y,y),inverse(3,n))
    x=mul(mul(u,u),y^1)
    ug=u if g==1 else mul(u,mul(u,u))
    u8=u
    for _ in range(3):u8=mul(u8,u8)
    x4=mul(mul(x,x),mul(x,x))
    check(mul(x4,ug^1)==mul(u8,x^1),"compositum")
    du=sum(((u>>i)&1)<<(i-1) for i in range(1,n,2))
    diff=mul(mul(du,1 if g==1 else mul(u,u)),inverse(ug^1,n))
    check(diff&(-diff)==(1<<(8 if g==1 else 12)),"differential")
    return u,x,diff

def log_digits(n):
    z=1
    out={}
    for r in range(8 if n==5 else 4):
        out[z]=(r,0)
        if n==5:out[times(z,9,n)]=(r,1)
        z=times(z,3,n)
    check(z==1 and len(out)==(1<<(n-1)),"coordinates on units")
    return out

def run(g):
    n,m=(16,5) if g==1 else (12,3)
    u,x,diff=field(g)
    nu,nx=coordinates(u,4,m),coordinates(x,8,3)
    lu,lx=log_digits(m),log_digits(3)
    data=[(*lu[nu(j)],lx[nx(j)][0]) for j in range(1,24)]
    check(data[n-2][2]==2 and data[n-2][:2]==(0,0),"last digit")
    check(all(t==(0,0,0) for t in data[n-1:]),"all dropped digits")
    H=(diff>>(24-n))%(1<<n)
    check(H==(1793 if g==1 else 65),"differential coefficients")
    check(data[n//2-1:n-1]==(
        [(0,0,0),(0,0,0),(0,0,2),(4,0,2),(0,0,0),(0,0,0),(0,0,2),(0,0,2)] if g==1 else
        [(2,0,2),(2,0,2),(0,0,0),(0,0,0),(0,0,0),(0,0,2)]),"high digit norms")
    survivor=35 if g==1 else 1
    rem=survivor
    N1=N2=1
    for j in range(1,n):
        if (rem>>j)&1:
            rem=times(rem,inverse(1+(1<<j),n),n)
            N1=times(N1,nu(j),m)
            N2=times(N2,nx(j),3)
    check((N1,N2)==((7,5) if g==1 else (1,1)),"survivor norms")
    # Enumerate one copy of every unit below precision n by a triangular product.
    vec=[(diff,0,0,0)]
    for j,(r,h,s) in enumerate(data[:n-1],1):
        vec += [(a^(a<<j),b+r,c+h,d+s) for a,b,c,d in vec]
    # Compress after reading the additive sign. Keep integer multiplicity.
    counts={}
    for a,b,c,d in vec:
        key=(b%8,c%2,d%4)
        counts[key]=counts.get(key,0)+(-1)**((a>>23)&1)
    rows=[]
    for r,h,s in product([1,3,5,7] if g==1 else [2,6],[0,4] if g==1 else [0],[2,6]):
        v=[0]*4
        for (b,c,d),weight in counts.items():
            e=(-r*b-h*c-s*d)%8
            v[e%4] += weight*(-1)**(e//4)
        check(sum(map(abs,v))==2**(n//2),"one eighth root")
        k=next(i for i,s0 in enumerate(v) if s0!=0)
        phase=k+4*(v[k]<0)
        centered=(phase+(3*r if g==1 else 0))%8
        check(phase==((r+h)%8 if g==1 else 0),"octic phase")
        rows.append([r,h,s,*v,phase,centered])
    return {"g":g,"signal":(diff>>(24-n))%(1<<n),"generator_digits":data,
            "units":len(vec),"rows":rows}

if __name__=="__main__":
    print(json.dumps([run(1),run(3)]))
