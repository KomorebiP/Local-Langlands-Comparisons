"""Mixed pair cancellation. Phases in exponents on i before residue twist."""
from S6q_mixed import *

def norm_prime(prime,d,n):
    # constant coefficient of the relation on rho^d, divided by the prime.
    basis=[sh(power(prime,i,d*(n+1)),j) for i in range(n+1) for j in range(d)]
    z={d:1}
    out={}
    while z:
        k=min(z)
        b=m(z[k],sq(basis[k][k]))
        if not k%d:out[k//d-1]=b
        z=cut(add(z,value(basis[k],b)),(n+1)*d)
    assert out[0]==sq(prime[d])
    return out

def gauss(n,J,char):
    # n even, J the additive unit, return the phase exponent and leading unit.
    G={}
    for i in range(n//2+1,n+1):
        values=[char({0:1,i:x}) for x in (1,2,3)]
        z,=[z for z in range(4) if [2*trace(m(z,x)) for x in (1,2,3)]==values]
        if z:G[n-i]=z
    V=prod(G,inv(J,n//2),n//2)
    terms=[0]*4
    for b in range(4):
        w=add(V,{n//2:b})
        y=trace(prod(w,J,n+1).get(n,0))
        terms[(2*y-char(w))%4]+=1
    ans,=[i for i in range(4) if terms[i]-terms[(i+2)%4]==2]
    assert terms[(ans+1)%4]==terms[(ans+3)%4]
    return ans,V[0]

def table(e,j):
    pi,u,J=field(1,e,j)
    # C=rho^-55 instead of pi^-15. Leading factor in the differential.
    H=prod(J,power(sh(pi,-4),15,15),15)
    nt=norm_map(pi,4,7)
    nb=norm_map(u,20,3)
    nt0=unit_log(norm_prime(pi,4,7),7)
    nb0=unit_log(norm_prime(u,20,3),3)
    @lru_cache(None)
    def logs(z):
        return unit_log(nt(dict(z)),7),unit_log(nb(dict(z)),3)
    for p,l in product(range(4),repeat=2):
        if p%2!=trace(j) or l%2!=trace(m(3,j)):continue
        b=beta(j,p,l)
        B,_=gauss(2,value(inv({0:1,1:j},3),j),lambda x:evaluate(b,unit_log(x,3)))
        results=[]
        for a in tower_line(1,e):
            def gamma(z):
                v,w=logs(tuple(sorted(z.items())))
                return (evaluate(a,v)+evaluate(b,w))%4
            A,_=gauss(6,power(hfun({1:1},1,e,7),-3,7),lambda x:evaluate(a,unit_log(x,7)))
            num,d=gauss(14,H,gamma)
            ext=(evaluate(a,nt0)+evaluate(b,nb0))*55
            # tame weight: N_M/E(rho) has leading j^20=j²; denominator unit d, d^80=d²
            weight=sq(m(sq(j),d))
            results.append(((num+ext-A-5*B)%4,weight,B,d))
        assert results[0]==results[1]
        yield p,l,*results[0]

def run_drop():
    out={}
    for e,j in product(range(4),(1,2,3)):
        for p,l,z,w,B,d in table(e,j):
            out[e,j,p,l]=(z,w,B)
    for (e,j,p,l),(z,w,B) in out.items():
        f=(p+2*trace(e))%4
        g=(l+2*trace(m(2,e)))%4
        assert z==out[0,j,f,g][2] and w==sq(j)
        assert B==(0 if line_arg(j,j,p,l,j)==0 else l if j==1 else p)
    assert len(out)==48
    return out

if __name__=='__main__':
    print(len(run_drop()),"mixed drop comparisons, both tower choices")
