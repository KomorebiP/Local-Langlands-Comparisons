"""Arithmetic, GL8 Swan six, four quartic inductions at index three."""
from functools import lru_cache
from itertools import product
from collections import defaultdict
from S6q_mixed import field

# Coefficients in F_8 or its binary subfield.
def multiply(a,b):
    c=0
    while b:
        if b&1:c^=a
        a<<=1
        if a&8:a^=11
        b>>=1
    return c
M=[[multiply(a,b) for b in range(8)] for a in range(8)]
def m(*xs):
    b=1
    for a in xs:b=M[a][b]
    return b
def pp(a,j):return m(*([a]*(j%7))) if a else 0
def tr(a):return a^pp(a,2)^pp(a,4)
def sq(a):return M[a][a]
def cut(x,n):return {i:b for i,b in x.items() if i<n and b}
def shift(x,j):return {i+j:b for i,b in x.items() if b}
def scale(x,b):return {i:M[a][b] for i,a in x.items() if a and b}
def add(*xs):
    z={}
    for x in xs:
        for i,b in x.items():z[i]=z.get(i,0)^b
    return cut(z,500)
def mul(x,y,n):
    z={}
    for i,a in x.items():
        for j,b in y.items():
            if i+j<n:z[i+j]=z.get(i+j,0)^M[a][b]
    return cut(z,n)
def inv(x,n):
    a=pp(x[0],-1)
    z={0:a}
    L=[(i,b) for i,b in x.items() if i]
    for i in range(1,n):
        r=0
        for j,b in L:
            if j<=i:r^=M[b][z.get(i-j,0)]
        if r:z[i]=M[r][a]
    return z
def power(x,k,n):
    if k<0:return power(inv(x,n),-k,n)
    z={0:1}
    while k:
        if k&1:z=mul(z,x,n)
        x=mul(x,x,n)
        k>>=1
    return z
def sub(f,x,n):
    y={}
    for i in range(min(max(f,default=0),n//min(x)),-1,-1):
        y=add(mul(x,y,n),{0:f.get(i,0)})
    return y
def deriv(x):return {i-1:a for i,a in x.items() if i%2}
def ulog(x,n,f):
    x=cut(scale(x,pp(x[0],-1)),n)
    for i in range(1,n):
        for b in (1,2,4)[:f]:
            if x.get(i,0)&b:
                yield i,b
                x=mul(x,inv({0:1,i:b},n),n)
    assert x=={0:1}
def nres(x,n,f):
    z={0:1}
    for _ in range(f):
        z=mul(z,x,n)
        x={i:sq(b) for i,b in x.items()}
    assert set(z.values())=={1}
    return z
def norm_map(prime,d,n):
    basis=[shift(power(prime,i,d*n),j) for i in range(n) for j in range(d)]
    def reduce_x(y):
        x=cut(y,n*d)
        col=[{} for _ in range(d)]
        while x:
            k=min(x)
            b=m(x[k],pp(basis[k][k],-1))
            col[k%d][k//d]=b
            x=cut(add(x,scale(basis[k],b)),n*d)
        return col
    def norm(x):
        A=[reduce_x(shift(x,j)) for j in range(d)]
        det={0:1}
        for i in range(d):
            det=mul(det,A[i][i],n)
            assert A[i][i].get(0)==x[0]
            q=inv(A[i][i],n)
            for j in range(i+1,d):
                if A[j][i]:
                    b=mul(q,A[j][i],n)
                    for k in range(i+1,d):
                        A[j][k]=add(A[j][k],mul(A[i][k],b,n))
        return det
    return norm,lambda:shift(reduce_x({d:1})[0],-1)

# Characters on units and Gauss sums. All exponents are on i.
def gauss(n,J,char,f):
    B=(1,2,4)[:f]
    G={}
    for j in range(n//2+1,n+1):
        values=[char({0:1,j:b}) for b in B]
        a,=[a for a in range(1<<f) if [2*tr(m(a,b)) for b in B]==values]
        if a:G[n-j]=a
    V=mul(G,inv(J,(n+1)//2),(n+1)//2)
    assert V[0]
    totals=[0]*4
    for b in range(1 if n%2 else 1<<f):
        y=add(V,{n//2:b})
        totals[(2*tr(mul(J,y,n+1).get(n,0))-char(y))%4]+=1
    r=totals[0]-totals[2]
    i=totals[1]-totals[3]
    # The normalized square has a fourth-root phase, even for even n.
    d=r*r+i*i
    assert d==(1 if n%2 else 1<<f)
    a=[(d,0),(0,d),(-d,0),(0,-d)].index((r*r-i*i,2*r*i))
    j=[(1,0),(0,1),(-1,0),(0,-1)].index((r,i)) if n%2 else None
    return V,j,a
def beta(x,f):
    return sum((1 if j==1 else 2) for j,b in ulog(nres(x,3,f),3,1))%4
def first(x):return m(x.get(1,0),pp(x[0],-1))
def mu_choices(P,f,C):
    B=(1,2,4)[:f]
    for signs in product((0,2),repeat=f):
        chars={b:tr(m(C,b,b))+v for b,v in zip(B,signs)}
        def mu(x):
            return sum(chars[b] if j==1 else 2*tr(m(C,b)) for j,b in ulog(x,3,f))%4
        yield mu
def standard(P,d,f,mu):
    u=scale(shift(inv({0:1,1:1,2:d},8),2),P)
    ns,sp=norm_map(u,2,3)
    J=scale(inv(mul({0:1,1:1,2:d},{0:1,1:1,2:d^P},5),5),P)
    _,_,S2=gauss(2,J,mu,f)
    _,A,_=gauss(3,J,lambda x:(mu(x)+beta(ns(x),f))%4,f)
    mu2=(mu({0:1,1:1,2:d})+2*d)%4
    return (S2+5*mu2)%4,(A+3*mu2+6*beta(sp(),f)+2*tr(P))%4
def cubic(P,d,C,f,mu):
    a=pp(P,5)
    B=pp(a,-5)
    x=m(C,pp(B,-1))
    y=pp(B,-4)
    V=scale({0:1,1:x,2:y},m(B,pp(P,-1)))
    nz={0:1,1:pp(x,3)^m(x,y),2:pp(y,3)}
    H=scale(inv(mul({0:1,3:1,6:d},{0:1,3:1,6:d^P},8),8),P)
    h=mul(H,V,8).get(7,0)
    pol={-7:B,-5:pp(B,4),-1:pp(m(B,d^1),2)^B}
    residue=mul(pol,mul(deriv(V),inv(V,8),8),1).get(-1,0)
    return (2*tr(h^residue^P)-mu(nz))%4

def composite(u,J,P,d):
    # Q=K(s), z=rho^3*(1/s+g), z²+rho³z=rho^6*A
    H=add(shift(scale(inv(shift(u,-20),60),P),-20),{0:d})
    g={}
    while True:
        j=min([j for j in H if j<0 and j%2==0],default=None)
        if j is None:break
        b=pp(H[j],4)
        H=add(H,{j:H[j],j//2:b})
        g=add(g,{j//2:b})
    assert min(H)==-5 and min(g)==-10
    # H7=rho^5 * H
    n=72
    H7=shift(H,5)
    rho={2:pp(H7[0],-1)}
    for _ in range(n):
        w=mul(add({2:1},shift(power(rho,3,n),1)),inv(sub(H7,rho,n),n),n)
        if w==rho:break
        rho=w
    else:raise ArithmeticError('quadratic prime')
    assert min(deriv(rho))==6
    su=add(sub(shift(g,10),rho,n),shift(power(rho,7,n),1))
    s=mul(power(rho,10,n),inv(su,n),n)
    assert min(s)==20
    assert mul(sub(u,rho,n),add({0:1},s,scale(power(s,2,n),d)),n)==scale(power(s,2,n),P)
    R=shift(rho,-2)
    Hq=mul(mul(sub(J,rho,24),power(R,-15,24),24),shift(deriv(rho),-6),24)
    return rho,s,Hq

def tower(e,P,d,f):
    pi,u,J0=field(1,e,1)
    J=mul(J0,power(shift(pi,-4),15,15),15)
    nt,_=norm_map(pi,4,7)
    nb,_=norm_map(u,20,3)
    _,nb0=norm_map(u,20,4)
    last={0:1,15:1}
    assert nt(last)==({0:1,5:1,6:1} if e else {0:1,5:1})
    assert nb(last)=={0:1}
    rho,s,Hq=composite(u,J,P,d)
    nr,_=norm_map(rho,2,15)
    ns,_=norm_map(s,20,3)
    @lru_cache(None)
    def logs(terms):
        x=nres(dict(terms),15,f)
        return list(ulog(nt(x),7,1)),beta(nb(x),1)
    @lru_cache(None)
    def norms(terms):
        x=dict(terms)
        return nr(x),ns(x)
    # Both tower orientations from S6r-octic (6), in exponents modulo four.
    for z1,z3,z5 in (((1,3,0),(3,1,0)) if e==0 else ((0,1,2),(0,3,2))):
        assert (z5+2*e)%4==0
        vals=[0,z1,2*z1,z3,0,z5,2]
        def gamma(x):
            v,b=logs(tuple(sorted(x.items())))
            return (sum(vals[j] for j,a in v)+b)%4
        V,_,_=gauss(14,J,gamma,f)
        D=2*tr(m(P,first(nb(V)))) # Delta(N V)
        E=2*tr(first(nb0())) if P!=1 else 0
        def base(x):return gamma(norms(tuple(sorted(x.items())))[0])
        _,b,_=gauss(23,Hq,base,f)
        phases=[]
        for mu in mu_choices(P,f,1 if P==1 else sq(P)):
            def lift(x):
                y,z=norms(tuple(sorted(x.items())))
                return (gamma(y)+mu(z))%4
            _,a,_=gauss(23,Hq,lift,f)
            phases.append((a-b+D+E)%4)
        yield tuple(phases)
def rows():
    result=defaultdict(set)
    for P,d in ((1,0),(1,1),(2,0),(4,0),(6,0)):
        f=1 if P==1 else 3
        C=1 if P==1 else sq(P)
        RR=[]
        for e in (0,1):
            raw=set(tower(e,P,d,f))
            expected=0 if P!=1 and e else 2
            assert raw=={tuple([expected]*(1<<f))}
            RR.append(next(iter(raw)))
        for i,mu in enumerate(mu_choices(P,f,C)):
            S,A=standard(P,d,f,mu)
            G=cubic(P,d,C,f,mu)
            S,A,G=[v*f%4 for v in (S,A,G)]
            r=[(RR[e][i]*f+2*(1+e)-A)%4 for e in (0,1)]
            result[('I' if f==1 else 'J')+str(2*G)].add((d,S,A,*r))
    return result
if __name__=='__main__':
    data=rows()
    assert data=={'I0':{(0,0,2,2,0)},'I4':{(1,0,0,0,2)},
                  'J2':{(0,3,2,2,2)},'J6':{(0,1,0,0,0)}}
    print('label  P_R0/W  P_R1/W  P_+^2/W^3  P_-/P_+  (exponents on zeta_8)')
    for k in sorted(data):
        (d,S,A,r0,r1),=data[k]
        I=k.startswith('I')
        out=(2*r0,2*r1,(4*I+3+2*S-6*A)%8,(5+(4*d if I else 4+2*S))%8)
        assert out=={'I0':(4,0,3,5),'I4':(0,4,7,1),
                     'J2':(4,4,5,7),'J6':(0,0,5,3)}[k]
        print(k,*out)
