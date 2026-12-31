"""Equal-characteristic line sums for S6r-octic.md. Bit i stores coefficient of prime^i."""
from functools import lru_cache


def deg(a):
    assert a
    return (a & -a).bit_length()-1


def cut(a,n):
    return a & ((1<<n)-1)


def mul(a,b,n):
    c=0
    while b:
        i=deg(b)
        c ^= a<<i
        b &= b-1
    return cut(c,n)


def inv(a,n):
    assert a&1
    v=1
    for i in range(1,n):
        if (mul(v,a,i+1)>>i)&1:
            v ^= 1<<i
    return v


def power(a,k,n):
    if k<0:
        return power(inv(a,n),-k,n)
    v=1
    while k:
        if k&1:
            v=mul(v,a,n)
        a=mul(a,a,n)
        k >>= 1
    return v


def root(a,k,n):
    assert a&1 and k&1
    z=k% (1<<n.bit_length())
    return power(a,pow(z,-1,1<<n.bit_length()),n)


def fixed(f,v):
    for _ in range(255):
        w=f(v)
        if w==v:
            return v
        v=w
    raise AssertionError("precision")


def deriv(a):
    return (a>>1) & int('55'*40,16)


def norms(prime,m,length):
    # Over O/(prime^m), compute norms of the large-field prime and the first unit generators.
    d=deg(prime)
    N=d*(m+1)
    base=[cut(power(prime,i,N)<<j,N) for i in range(m+1) for j in range(d)]
    def coords(y):
        v=[0]*d
        y=cut(y,N)
        while y:
            i=deg(y)
            v[i%d] ^= 1<<(i//d)
            y ^= base[i]
        return v
    p=coords(1<<d)[0]
    assert deg(p)==1
    out=[p>>1]
    for r in range(1,length):
        mat=[coords((1+(1<<r))<<j) for j in range(d)]
        det=1
        for i in range(d):
            assert mat[i][i]&1
            det=mul(det,mat[i][i],m)
            scale=inv(mat[i][i],m)
            for j in range(i+1,d):
                t=mul(scale,mat[j][i],m)
                if t:
                    for k in range(i+1,d):
                        mat[j][k] ^= mul(t,mat[i][k],m)
        out.append(det)
    return out


def action(x,ex):
    # ex[0] is the prime phase, unit powers use positive indices.
    n=len(ex)
    y=cut(x,n)
    s=0
    for i in range(1,n):
        if (y>>i)&1:
            s+=ex[i]
            y=mul(y,inv(1+(1<<i),n),n)
    assert y==1
    return s%8


def tensor(table,ex):
    return [(action(y,ex)+(ex[0] if i==0 else 0))%8 for i,y in enumerate(table)]


def full_sum(ex,f,D,phase):
    # Independent full Tate sum over binary units at smaller conductors.
    n=len(ex)
    coeff=[0]*8
    def walk(x,e,j):
        if j==n:
            coeff[(e+4*(x>>(n-1)))%8]+=1
            return
        walk(x,e,j+1)
        walk(cut(x^(x<<j),n),e-ex[j],j+1)
    walk(cut(f,n),(n+D)*ex[0]-phase,1)
    if n%2:
        coeff[1]-=1<<(n//2)
        coeff[7]-=1<<(n//2)
    else:
        coeff[0]-=1<<(n//2)
    assert coeff[:4]==coeff[4:]


def tate(ex,f,D):
    # Average on principal units of depth ceil(n/2). Solve for the surviving unit bit by bit.
    n=len(ex)
    j=(n+1)//2
    assert ex[-1]==4
    b=0
    for i in range(j,n):
        assert ex[i]%4==0
        b ^= (ex[i]//4)<<(n-1-i)
    z=mul(b,inv(f,n),n//2)
    assert z&1
    phases=[]
    for a in range(1+(n%2)):
        y=z ^ (a<<(n//2))
        phases.append(((n+D)*ex[0]-action(y,ex)+4*(mul(y,f,n)>>(n-1)))%8)
    if n%2:
        diff=(phases[1]-phases[0])%8
        assert diff in (2,6)
        phases[0]=(phases[0]+(1 if diff==2 else -1))%8
    if n<=19:
        full_sum(ex,f,D,phases[0])
    return phases[0]



@lru_cache(None)
def monomial(g):
    n=80
    if g==1:
        u=fixed(lambda a:cut(16^(a<<4)^mul(3,mul(a,a,n),n),n),0)
        x=2
    else:
        X=lambda a:cut(4^a^mul(5,power(a,3,n),n),n)
        u=fixed(lambda a:mul(power(X(a),2,n),inv(3,n),n),0)
        x=X(u)
    v=mul(mul(u,u,n),1^x,n)
    assert deg(u)==4 and deg(v)==8
    ug=power(u,g,n)
    assert mul(power(v,4,n),1^ug,n)==mul(power(u,8,n),1^v,n)
    f=mul(deriv(ug),inv(1^ug,n),n-1)
    D,length=(8,15) if g==1 else (12,10)
    assert deg(f)==D
    return norms(u,7-g,length),norms(v,3,length),f>>D,D


def primary(j,l,g):
    if g==3:
        return [0,2*j,4*j%8,4]
    return [0,j,2*j%8,4*l,4*j%8,4]


def mono(j,l,p,g):
    h,a,f,D=monomial(g)
    x=tensor(h,primary(j,l,g))
    y=tensor(a,[0,p,4])
    return tate([(r+s)%8 for r,s in zip(x,y)],f,D)


@lru_cache(None)
def tower(e,g):
    n=144
    b=24-5*g
    def next_s(S):
        s=S<<4
        h=root(1^power(s,5*g,n+64),5,n+64)
        a=(power(h,3,n+60)^1)>>(20*g)
        f=mul(a,power(S,-5*g,n),n)
        if e:
            a=power(h,2,n+64)^1
            f ^= (mul(a,power(s,3,n),n) if g==1 else mul(a>>28,power(S,-7,n),n))
            f ^= power(s,b-1,n)
        f ^= power(s,b,n) ^ power(s,b-6,n)
        return root(mul(f,inv(1^(1<<(3*b)),n),n),b,n)
    S=fixed(next_s,1)
    s=cut(S<<4,n)
    u=power(s,5,n)
    ug=power(u,g,n)
    h=root(1^ug,5,n)
    v=mul(power(s,8,n),inv(h,n),n)
    a=1^(power(s,6,n+b)>>b)
    if e:
        a ^= power(s,2,n)^u
    pi=mul(power(s,2,n),root(a,-3,n),n)
    assert deg(pi)==8 and deg(u)==20 and deg(v)==32
    # x^4+x=v^(-3)+e*v^(-2)+1, x=pi^-3.
    h0=mul(power(pi>>8,4,96),inv(v>>32,96),96)
    assert power(h0,3,96)^(mul(power(pi,4,96),power(h0,2,96),96) if e else 0)==1^power(pi,9,96)^power(pi,12,96)
    f=mul(deriv(ug),inv(1^ug,n),n-1)
    D,length=(76,39) if g==1 else (86,19)
    assert deg(f)==D
    return norms(u,7-g,length),norms(pi,7,length),f>>D,D


def tower_char(e,orient):
    # Unit choices from the cyclic quartic over N. Prime shift fixed by W(R_e)=1.
    a=[0,2,4,6,0,0,4] if not e else [0,0,0,2,0,4,4]
    a=[(orient*y)%8 for y in a]
    a[0]=tate(a,1^(e<<4),8)
    assert a[0]%2==1 and tate(a,1^(e<<4),8)==0
    return a


def primitive(j,l,e,g,orient=1):
    h,r,f,D=tower(e,g)
    a=tensor(h,primary(j,l,g))
    b=tensor(r,tower_char(e,orient))
    T=tate([(x+y)%8 for x,y in zip(a,b)],f,D)
    return 5*(T+4*(len(a)+D))%8


def check():
    raw={(1,0):[0,6,6,2,4,6,2,2],
         (1,1):[0,4,2,4,4,4,6,4],
         (3,0):[4,2,4,6]}
    count=0
    for (g,l),row in raw.items():
        for j,standard in enumerate(row):
            assert tate(primary(j,l,g),inv(1^(1<<g),7-g),g-1)==standard
            b=j%2
            c=b^l
            a0,a1=[primitive(j,l,e,g) for e in (0,1)]
            assert [a0,a1]==[primitive(j,l,e,g,-1) for e in (0,1)]
            if g==1:
                assert a0==(j+4*b*l)%8 and a1==(a0+4*c)%8
            else:
                assert a0==standard and a1==(a0-2*j)%8
            for sign in (1,-1):
                m=mono(j,l,sign*2%8,g)
                if g==1:
                    assert m==(sign*(1+2*l)+2*b*j)%8
                else:
                    assert m==(standard-2*j+(2*sign if b==0 else 0))%8
                # All exponents hereafter in 64ths, test p=i^sign and shift w.
                w=-4*sign
                for z in range(j if g==1 else 4,64,8):
                    W=standard*8+6*z
                    I=4*W
                    assert (I-(24*j if g==1 else 32))%64==0
                    swR=23 if g==1 else 21
                    swC=23 if g==1 else 22
                    R=a0*8+swR*z
                    R1=a1*8+swR*z
                    C=m*8+swC*(z+w)
                    if g==1:
                        assert (2*R-W-I*(b+2*c))%64==0
                        assert (R1-R-32*c)%64==0
                        assert (C-R-w+16*sign*(1-l)-I*(1-2*b)-32*b*c)%64==0
                    else:
                        assert (2*R-3*W-16*j*b)%64==0
                        assert (R1-R+16*j)%64==0
                        assert (C-W-22*w+16*j-16*sign*(1-b))%64==0
            count+=4
    assert count==80
    print("80 octic entries checked, both tower orientations and all centered shifts.")


if __name__=="__main__":
    check()
