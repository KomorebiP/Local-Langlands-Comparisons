"""Swan five: length-two Witt evaluation over the binary plane field and a cubic test."""
from S5m_octic import times,inverse,coordinates,check,log_digits
import json

def power(x,m,n=104):
    y=1
    for _ in range(m):
        y=times(y,x,n)
    return y
def support(x,off):
    return [j-off for j in range(x.bit_length()) if (x>>j)&1]
def evaluate(e):
    n=104
    G=1
    for _ in range(20):
        inv=inverse(G,n)
        v=power(inv,3)<<8
        h=(1^(e*v)^(power(inv,13)<<35)^power(v,5))&((1<<n)-1)
        if G==h: break
        G=h
    else:         raise ValueError('series convergence')
    # B=x+e/v^4 and C=e/v^9
    q=support((power(G,2)<<27)^(e*power(G,12)),32)
    c=support(e*power(G,27),72)
    # Ghost coordinate 1 modulo 4; lifts of all coefficients are 0 or 1.
    def digit(j):
        def resid(m):
            return (j*(-1)**(m//j-1)) if m>0 and m%j==0 else 0
        return (sum(resid(-x-y) for x in q for y in q)+2*sum(resid(-z) for z in c))%4
    rho=[digit(j) for j in range(1,73)]
    check(not any(rho[10:]) and rho[9]==2,'Witt break')
    # beta pulls through w=v^3. Compute the norm to v and evaluate the cubic norm.
    nv=coordinates(v,8,7)
    def cubic_norm(x):
        # Group v^j by j mod 3 and use N(A+vB+v^2 C)=A^3+w B^3+w^2 C^3+w ABC.
        a,b,c=[sum(((x>>(3*i+r))&1)<<i for i in range(3)) for r in range(3)]
        return (power(a,3)^(power(b,3)<<1)^(power(c,3)<<2)^(times(times(a,b,3),c,3)<<1))&7
    log=log_digits(3)
    beta=[log[cubic_norm(nv(j))][0] for j in range(1,24)]
    check(not any(beta[13:]) and beta[12]==2,'beta break')
    add=power(G,5,14)
    out=[]
    for sign in (1,-1):
        # Product of 1+pi^j over a subset enumerates every unit mod pi^14 once.
        tab=[(1,0)]
        for j in range(1,14):
            tab+=[((x^(x<<j))&16383,(a+rho[j-1]+sign*beta[j-1])%4) for x,a in tab]
        check(len({x for x,a in tab})==8192,'units')
        counts=[sum((-1)**(times(x,add,14)>>13) for x,a in tab if (-a)%4==k) for k in range(4)]
        out.append([counts[0]-counts[2],counts[1]-counts[3]])
    return dict(e=e,rho=rho[:13],beta=beta[:13],add=support(add,0),sums=out)
if __name__=='__main__':
    print(json.dumps([evaluate(e) for e in [0,1]]))
