"""Binary Swan-seven octic inductions. All phases are exponents on zeta_8."""
from functools import lru_cache
from itertools import product
from S6r_octic import (deg, cut, mul, power, root, fixed, inv, norms, tensor, tate,
                       tower_char, full_sum)


def base(u,g,h,n):
    return power(u,g,n)^(power(u,4,n) if h else 0)


def diff(u,g,h,n):
    ug=base(u,g,h,n)
    deriv=(ug>>1)&sum(1<<i for i in range(0,n,2))
    f=mul(deriv,inv(1^ug,n),n-1)
    return f>>deg(f),deg(f)


@lru_cache(None)
def monomial(g,h):
    n=80
    if g==1:
        u=fixed(lambda a:cut(16^(a<<4)^mul(3,mul(a,a,n),n),n),0)
        x=2
    else:
        X=lambda a:cut(4^power(a,g-2,n)^(power(a,2,n) if h else 0)^mul(5,base(a,g,h,n),n),n)
        u=fixed(lambda a:mul(power(X(a),2,n),inv(3,n),n),0)
        x=X(u)
    v=mul(mul(u,u,n),1^x,n)
    assert deg(u)==4 and deg(v)==8
    assert mul(power(v,4,n),1^base(u,g,h,n),n)==mul(power(u,8,n),1^v,n)
    f,D=diff(u,g,h,n)
    assert D=={1:8,3:12,5:20}[g]
    return norms(u,8-g,28-D),norms(v,3,28-D),f,D


@lru_cache(None)
def tower(e,g,h):
    n=176
    d={1:19,3:9,5:3}[g]
    def next_s(S):
        s=S<<4
        a=root(1^base(power(s,5,n+100),g,h,n+100),5,n+100)
        def divide(v,r):
            if r>=0:
                return mul(v,power(s,r,n),n)
            assert deg(v)>=-4*r
            return mul(v>>(-4*r),power(S,r,n),n)
        f=divide(power(a,3,n+100)^1^(power(s,20,n+100) if h else 0),d-24)
        if e:
            f ^= divide(power(a,2,n+100)^1,d-16)^power(s,d-1,n)
        if h:
            f ^= power(s,d-1,n)
        f ^= power(s,d,n)
        if g==5:
            assert not cut(f,8)
            # f = s^3 C. Return 1+s^3 C^2 before the odd-root update.
            f=1^(mul(power(f>>8,2,n),power(S,-3,n),n-4)<<4)
        else:
            f ^= power(s,d-6,n)
        return root(mul(f,inv(1^(1<<(3*d)),n),n),d,n)
    S=fixed(next_s,1)
    s=cut(S<<4,n)
    u=power(s,5,n)
    L=root(1^base(u,g,h,n),5,n)
    v=mul(power(s,8,n),inv(L,n),n)
    a=1
    if e:
        a ^= power(s,2,n)^u
    if g==5:
        # x*s^6 = 1 + s^6 q^-6 + s^6 C + e*s^2 + (e+h)*s^5.
        a ^= power(s,6,n+6)>>6
        L=root(1^base(power(s,5,n+80),g,h,n+80),5,n+80)
        C=0
        C ^= mul((power(L,3,n+72)^1^(power(s,20,n+72) if h else 0))>>72,power(S,-18,n),n)
        if e:
            C ^= mul((power(L,2,n+40)^1)>>40,power(S,-10,n),n)
        C ^= power(s,6,n)
        C ^= (power(s,5,n) if e^h else 0)
        a ^= C
    else:
        a ^= power(s,6,n+d)>>d
    if h:
        a ^= u
    pi=mul(power(s,2,n),root(a,-3,n),n)
    assert deg(pi)==8 and deg(u)==20 and deg(v)==32
    h0=mul(power(pi>>8,4,128),inv(v>>32,128),128)
    assert power(h0,3,128)^(mul(power(pi,4,128),power(h0,2,128),128) if e else 0)==1^power(pi,9,128)^power(pi,12,128)
    f,D=diff(u,g,h,n)
    assert D=={1:76,3:86,5:108}[g]
    return norms(u,8-g,140-D),norms(pi,7,140-D),f,D


def labels():
    for j,l,r in product(range(8),(1,3),(0,1)):
        yield 1,0,j,l,r
    for j,l in product((1,3,5,7),(0,2)):
        yield 3,0,j,l,0
    for h,j in product((0,1),(2,6)):
        yield 5,h,j,0,0


def character(g,j,l,r):
    a=[0,j,2*j%8,2*l,4*j%8,4*r,4][:8-g]
    assert a[-1]==4
    return a


def pair(data,lam,test):
    A,B,f,D=data
    x=tensor(A,lam)
    y=tensor(B,test)
    return tate([(a+b)%8 for a,b in zip(x,y)],f,D)


def compute(g,h,j,l,r):
    a=character(g,j,l,r)
    W=tate(a,inv(1^(1<<g)^(h<<4),8-g),g-1)
    R=[]
    for e in (0,1):
        T=[5*pair(tower(e,g,h),a,tower_char(e,o))%8 for o in (1,-1)]
        assert T[0]==T[1]
        R.append(T[0])
    C=[pair(monomial(g,h),a,[0,2*sign%8,4]) for sign in (1,-1)]
    return W,*R,*C



def check():
    standard={
        (1,1,0):(7,4,5,6,3,0,1,2),
        (1,1,1):(7,5,3,5,7,5,3,5),
        (1,3,0):(1,6,7,0,5,2,3,4),
        (1,3,1):(1,3,5,3,1,3,5,3),
        (3,0,0):(7,1,7,1),
        (3,2,0):(2,2,6,6),
        (5,0,0):(7,1)
    }
    count=0
    for g,h,j,l,r in labels():
        W,R0,R1,Cp,Cm=compute(g,h,j,l,r)
        assert W==standard[g,l,r][j//(1<<(g//2))]
        if g==1:
            vals=(r*(1-j%2)*4,(1+r*(1-j%2))*4,j*r*4,j*r*4)
            expected=(4*(1+j+r),4*(j+r),2+4*(1+j),-2+4*(1+j))
        elif g==3:
            vals=(2*l,2*l,2*l-2,2*l+2)
            expected=(4,4,4,4)
        else:
            vals=(4,4,2,6)
            expected=(0,0,0,0)
        assert (R0,R1,Cp,Cm)==tuple(v%8 for v in vals)
        assert tuple((a+b-4*W)%8 for a,b in zip((R0,R1,Cp,Cm),(0,0,2,-2)))==tuple(v%8 for v in expected)
        count+=1
    assert count==44
    # Conductors below 20 are exhaustively checked by S6r_octic.tate.
    # Check one entire conductor-20 sum in addition.
    a,b,f,D=monomial(1,0)
    ex=[(x+y)%8 for x,y in zip(tensor(a,character(1,5,3,1)),tensor(b,[0,2,4]))]
    full_sum(ex,f,D,4)
    print("44 octic standards and 176 quartic entries verified, including both tower orientations.")


if __name__=='__main__':
    check()
