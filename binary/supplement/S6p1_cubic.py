"""Independent binary Tate checks for the cubic unit translations of S6p-upper-one §§3–4."""
from itertools import product


def mul(a,b,n):
    z=0
    while b:
        if b&1: z^=a
        b>>=1
        a<<=1
    return z&((1<<n)-1)


def power(a,m,n):
    v=1
    for _ in range(m):
        v=mul(v,a,n)
    return v


def norm(U,w,d,n):
    basis=[power(w,h,d*n)<<i for h in range(n) for i in range(d)]
    rows=[]
    for i in range(d):
        x=U<<i
        line=[0]*d
        for j,a in enumerate(basis):
            if (x>>j)&1:
                line[j%d]^=1<<(j//d)
                x^=a
        rows.append(line)
    det=1
    for i in range(d):
        z=rows[i][i]
        assert z&1
        det=mul(det,z,n)
        for m in range(i+1,d):
            scale=mul(rows[m][i],power(z,7,n),n)
            for j in range(i+1,d):
                rows[m][j]^=mul(scale,rows[i][j],n)
    return det


def chars(n):
    if n==6:
        for j,l in product(range(8),range(2)):
            yield {mul(mul(power(3,a,n),power(9,b,n),n),power(33,c,n),n):(a*j+4*l*b+4*c)%8
                   for a,b,c in product(range(8),range(2),range(2))}
    elif n==5:
        for j,l in product(range(1,8,2),range(2)):
            yield {mul(power(3,a,n),power(9,b,n),n):(j*a+4*l*b)%8
                   for a,b in product(range(8),range(2))}
    elif n==4:
        for j in range(4):
            yield {mul(power(3,a,n),power(9,b,n),n):(2*j*a+4*b)%8
                   for a,b in product(range(4),range(2))}
    elif n==3:
        for j in (1,3):
            yield {power(3,a,n):2*j*a%8 for a in range(4)}
    else:
        raise ValueError(n)


def test(d,g,k):
    # u=v^3, w=v^d / (1+v^(3g))^(1/3)
    n=d*k-3*g+1
    a=n//2
    q=7-g if d==8 else 3
    f=1+(1<<(3*g))
    h=power(f,21,64)
    assert mul(power(h,3,64),f,64)==1
    w=h<<d
    jset=list(range(a,n))
    u=1<<3
    P=1+u*u
    V={1,P,P+u**3,1+u,1+(w<<(2*3))}
    data={x:(norm(x,w,d,k+1),norm(x,u,3,q)) for x in V|{1+(1<<j) for j in jset}}
    count=0
    for B,M in product(chars(k+1),chars(q)):
        H=mul(power(f,63,n),power(h,64-k,n),n)
        # character on depth k−1 fixes the first correction to C
        if B[1+(1<<(k-1))]: H=mul(H,1+w,n)
        if k==3:
            U=1+u if d==4 else P+(u**3 if g==1 and M[3]%2 else 0)
        else:
            U=1+(w<<(2*3)) if d==8 and g==1 else 1
        for j in jset:
            z,t=data[1+(1<<j)]
            assert B[z]==4*((H>>(n-1-j))&1)
            assert (B[z]+M[t])%8==4*((mul(H,U,n)>>(n-1-j))&1)
        D,T=data[U]
        result=(4*((mul(H,U,n)>>(n-1))&1)-B[D]-M[T])%8
        if d==4:
            assert 2*result%8==(4 if k==3 else 0)
        elif k==4:
            assert result==0
        elif g==1:
            assert result==(-2*M[3]+M[3]*(4+M[9]))%8
        else:
            assert result==2*M[3]%8
        count+=1
    return count


if __name__=="__main__":
    print([(d,g,k,test(d,g,k)) for d,g in [(8,1),(8,3),(4,1)] for k in (3,4)])
