"""S6p lower comparisons, finite Tate digits. No external packages."""
from itertools import product
import S5a_checks as M
import s3_checks as s

def octics():
    for g in (1,3):
        n=19-3*g
        k=7-g
        f=1+(1<<g)
        w=M.power(1+(1<<(3*g)),21,16)<<8
        beta=[0]+[M.bb[M.norm(w,i)][0] for i in range(1,n)]
        units={M.mul(M.mul(M.power(3,i,k),M.power(9,j,k),k),M.power(33,h,k),k):(i,j,h)
               for i,j,h in product(range(8 if g==1 else 4),range(2),range(2 if g==1 else 1))}
        for j,l in product(range(8 if g==1 else 4),range(2 if g==1 else 1)):
            def char(U):
                x,y,z=units[U]
                return (j*x*(1 if g==1 else 2)+4*y*(l if g==1 else 1)+4*z)%8
            W=M.tate(k,M.traceSign(f,g,1,k),[0]+[char(1+(1<<h)) for h in range(1,k)])
            base=[0]+[char(M.norm_vu(i,k)) for i in range(1,n)]
            vals=[(M.tate(n,M.traceSign(f,g,3,n),[a+v*b for a,b in zip(base,beta)])-3*W)%8 for v in (2,6)]
            yield (g,j,l,W,*vals)

from S5a_checks import F,P,pow4,digit,tr,coNorm,compose,detnorm

def quadnorm(U,d,f):
    h=F(d,1)^F(s.mul(d,d),4)^F(1,5)^F(f==1,6)^F(1,7)
    a,b=0,0
    for j in reversed(range(26)):
        a,b=P(b,h,16)^digit(U,j),a^(b<<6)
    y=pow4(a,2,16)^P(P(b,b,16),h,16)^P(a,b,16)<<6
    z=1
    for j in (1,2,3):
        z=P(z,compose(y,F(j,1),16),16)
    return sum(F(s.mul(digit(z,3*i),pow4(d,2*i,1)),i) for i in range(6))

def quads(j,l,f):
    d=1 if f==1 else 3
    v=0
    for _ in range(10):
        v=P(pow4(d,2),F(1,2)^P(F(1,1),pow4(v,3))^P(pow4(d,2),pow4(v,4))^pow4(v,5)^(pow4(v,6) if f==1 else 0)^pow4(v,7))
    w=P(pow4(v,4),s.inv(1^pow4(v,2)^pow4(v,3)^(v<<2),40))
    dv=sum(F(digit(v,i),i-1) for i in range(1,40,2))
    u=P(d,pow4(v,3))
    A=1^(u if not j%2 else 0)^(pow4(u,2) if (j+l)%2 else 0)
    H=P(P(P(d,pow4(v,2)),dv)>>20,P(s.inv(1^u,30),P(s.inv(pow4(u>>12,6,28),28),A)))
    units={M.mul(M.mul(M.power(3,x,6),M.power(9,y,6),6),M.power(33,h,6),6):(x,y,h)
           for x,y,h in product(range(8),range(2),range(2))}
    def lam(U):
        z=quadnorm(U,d,f)
        if f==2:z=P(z,coNorm(z,6),6)
        x,y,h=units[sum(digit(z,i)<<i for i in range(6))]
        return (j*x+4*l*y+4*h)%8
    def rho(U):
        z=detnorm(U,w)
        assert z&12==0
        return 4*tr(digit(z,2),f)
    out=[]
    for mode in range(2):
        G=0
        for h in range(13,26):
            V=[]
            for x in range(1,2 if f==1 else 4):
                U=1^F(x,h)
                e=(lam(U)+mode*rho(U))%8
                assert e in (0,4)
                V.append(e//4)
            y=next(z for z in range(1<<f) if [tr(s.mul(z,x),f) for x in range(1,2 if f==1 else 4)]==V)
            G^=F(y,25-h)
        U=P(G,s.inv(H,13),13)
        phase=(4*tr(digit(P(H,U),25),f)-lam(U)-mode*rho(U))%8
        out.append((phase,[digit(U,k) for k in range(13)]))
    return out

def ij():
    def mm(a,b):
        v=0
        while b:
            if b&1:v^=a
            b>>=1;a<<=1
            if a&8:a^=11
        return v
    def p(a,j):
        z=1
        for _ in range(j%7):z=mm(z,a)
        return z
    def t(a):return a^p(a,2)^p(a,4) if a else 0
    for a in [1,2,4,6]:
        # a=P in F_8
        B=p(a,-5*5)
        C=1 if a==1 else 1^p(a,-1)
        K=C^p(a,-1)^p(a,-2)
        x=mm(B,p(a,2))
        y=mm(p(B,4),p(a,2))
        q=mm(K,p(a,2))
        m=p(x,3)^mm(x,y)
        n=mm(q,p(x,3))
        u=t(mm(K,m)^mm(n,p(a,-2)))
        v=t(mm(mm(B,q),p(x,2)^y)^mm(mm(p(B,4),q),x))
        yield (a,B,K,x,y,q,m,n,u,v)

def verify():
    cubic=[]
    quadratics=[]
    for row in octics():
        g,j,l,W,*vs=row
        b=j%2
        if g==1:
            c=l^b
            assert vs==[(6*j+v*(b-1)+4*(1+(1-b)*c))%8 for v in (2,6)]
            for f in (1,2):
                x,y=quads(j,l,f)
                d=1 if f==1 else 3
                assert x== (0,[1]+[0]*9+[d,0,0])
                assert y== (4*(1-b),[1]+[0]*9+[d,0,1])
                quadratics.append((j,l,f,x[0],y[0]))
        else:
            assert vs==[4*(1-b)]*2
        cubic.append(row)
    small=[]
    for a in (2,6):
        pair=[]
        for b in (0,4):
            chars=[0]+[a*M.bb[M.norm_vu(i,3)][0]+b*(i in (1,5)) for i in range(1,7)]
            pair.append(M.tate(7,1+8+64,chars))
        small.append(pair)
    assert small==[[3,5],[5,3]]
    rows=list(ij())
    assert [x[-2:] for x in rows]==[(1,1),(0,1),(0,1),(0,1)]
    return dict(octic_cubic=cubic,quadratic=quadratics,small=small,quartic=rows)

if __name__=="__main__":
    import json
    print(json.dumps(verify()))
