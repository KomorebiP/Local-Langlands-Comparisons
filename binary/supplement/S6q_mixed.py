"""Swan six. Tower times monomial over the unramified quadratic.
All local series in characteristic two. Indices of valuations use the current prime.
"""
from itertools import product
from functools import lru_cache
from collections import Counter
from s6_checks import trace, sq, mul as m
from S6p_towers import add,times,reduce_poles

def cut(x,n):
    return {i:a for i,a in x.items() if i<n and a}

def sh(x,j):
    return {i+j:a for i,a in x.items()}

def prod(x,y,n):
    z={}
    for i,a in x.items():
        for j,b in y.items():
            if i+j<n:z[i+j]=z.get(i+j,0)^m(a,b)
    return cut(z,n)

def deriv(x):
    return {i-1:a for i,a in x.items() if i%2}

def inv(x,n):
    a=sq(x[0])
    z={0:a}
    digits=[(i,b) for i,b in x.items() if i]
    for i in range(1,n):
        b=0
        for j,c in digits:
            if j<=i:b^=m(c,z.get(i-j,0))
        if b:z[i]=m(a,b)
    return z

def power(x,k,n):
    if k<0:return power(inv(x,n),-k,n)
    z={0:1}
    while k:
        if k%2:z=prod(z,x,n)
        x=prod(x,x,n)
        k//=2
    return z

def res(x):
    return trace(x.get(-1,0))

def value(x,b):
    return times(x,{0:b})

def hfun(pi,r,e,n):
    constant=add({0:1},power(pi,9,n),value(power(pi,12,n),sq(r)))
    shift=value(power(pi,4,n),e)
    h={0:1}
    for _ in range(n.bit_length()+1):
        y=add(shift,prod(constant,power(h,-2,n),n))
        if y==h:return y
        h=y
    raise ArithmeticError('fixed point')

def unit_log(x,n):
    # one factor 1+b*prime^j at a time, b in {1,omega}
    x=cut(value(x,sq(x[0])),n)
    out=[]
    for j in range(1,n):
        for b in [1,2]:
            if x.get(j,0)&b:
                x=prod(x,inv({0:1,j:b},n),n)
                out.append((j,b))
    assert x=={0:1}
    return out

@lru_cache(None)
def tower_line(r,e):
    pi={1:1}
    h=hfun(pi,r,e,32)
    p=m(r,e)
    X=add({-3:r},value(sh(times(h,h),-8),p))
    g=add({-4:sq(p),-2:p,-1:sq(p)})
    A=add(X,g,times(g,g))
    T=reduce_poles(add(value(sh(power(h,5,32),-20),m(sq(r),e)),times(X,g),times(g,g,A)))
    test=[]
    for j,b in product(range(2,7),(1,2)):
        z={j:b}
        zz=times(z,z)
        norm=add({0:1},z,times(zz,A))
        num=add(times(add(A,T),deriv(z)),times(T,zz,deriv(A)),
                times(A,A,z,deriv(z)),times(A,z,deriv(A)))
        test.append((unit_log(norm,7),2*res(times(num,inv(norm,14)))))
    parity={}
    for j,b in product((1,3),(1,2)):
        x={0:1,j:b}
        parity[j,b]=res(times(A,deriv(x),inv(x,7)))
    chars=[]
    for choice in product(range(2),repeat=4):
        d={v:a+2*y for (v,a),y in zip(parity.items(),choice)}
        for b in (1,2):
            for j in (2,4,6):
                if sq(b)==1:d[j,b]=2*d[j//2,1]%4
                else:
                    # (1+omega^2*pi^l) has same square-character rule via AS.
                    x={0:1,j//2:sq(b)}
                    d[j,b]=2*res(times(A,deriv(x),inv(x,7)))
            d[5,b]=2*trace(m(m(sq(r),e),b))
        if all(sum(d[v] for v in factors)%4==sign for factors,sign in test):chars.append(d)
    assert len(chars)==2 and all((chars[0][v]+chars[1][v])%4==0 for v in chars[0])
    assert sum(chars[0][v] for v in unit_log(h,7))%4==0
    return chars

def field(r,e,j):
    # implicit pi(ρ) solved by fixed point with contraction ≥1
    n=85
    pi={4:sq(j)}
    h=hfun({1:1},r,e,23)
    hm=power(h,-5,23)
    tail=sh(add(hm,{0:1,4:e}),-4)
    def subst(f,p):
        val={}
        for i in range(min(max(f,default=0),21),-1,-1):
            val=add(prod(val,p,n),{0:f.get(i,0)})
        return val
    for _ in range(n):
        H=subst(hm,pi)
        z=add({0:1},value(pi,e),sh(pi,1))
        y=prod(add({4:1},subst(tail,pi)),value(inv(prod(H,z,n),n),sq(j)),n)
        if pi==y:break
        pi=y
    else:raise ArithmeticError('field prime')
    u=prod(power(pi,5,n),z,n)
    assert prod(power(u,4,n),{0:1},n)==prod(prod(power(pi,20,n),H,n),add({0:1},value(u,j)),n)
    # C dt/t = ρ^-20 * J dρ with C=π^-15.
    assert min(deriv(pi))==8
    J=prod(prod(power(sh(pi,-4),-7,20),power(subst(h,pi),-3,20),20),sh(deriv(pi),-8),20)
    return pi,u,J

def norm_map(prime,d,n):
    # multiplication determinant on the basis 1,rho,...,rho^(d-1) over O/(prime^n)
    lifts=[power(prime,i,d*n) for i in range(n)]
    basis=[sh(lifts[i],j) for i in range(n) for j in range(d)]
    def norm(z):
        mat=[[{} for col in range(d)] for row in range(d)]
        for col in range(d):
            u=cut(sh(z,col),n*d)
            while u:
                k=min(u)
                i,j=divmod(k,d)
                b=m(u[k],sq(basis[k][k]))
                mat[j][col][i]=b
                u=cut(add(u,value(basis[k],b)),n*d)
        det={0:1}
        for i in range(d):
            assert mat[i][i].get(0)==z[0]
            det=prod(det,mat[i][i],n)
            invp=inv(mat[i][i],n)
            for j in range(i+1,d):
                if not mat[j][i]:continue
                s=prod(mat[j][i],invp,n)
                for k in range(i+1,d):
                    mat[j][k]=add(mat[j][k],prod(mat[i][k],s,n))
        return det
    return norm

def beta(h,p,l):
    assert p%2==trace(h) and l%2==trace(m(3,h))
    return {(1,1):p,(1,2):l,(2,1):2*trace(h),(2,2):2*trace(m(2,h))}

def evaluate(d,log):
    return sum(d[v] for v in log)%4

def line_arg(j,h,p,l,x):
    return evaluate(beta(h,p,l),unit_log(add({0:1,1:x}),3))

def mixed(r,e,j,bs):
    pi,u,J=field(r,e,j)
    nt=norm_map(pi,4,7)
    nb=norm_map(u,20,3)
    @lru_cache(None)
    def logs(z):
        return unit_log(nt(dict(z)),7),unit_log(nb(dict(z)),3)
    for h,p,l in bs:
        assert m(h,sq(j))!=sq(r)
        b=beta(h,p,l)
        ans=[]
        for a in tower_line(r,e):
            def gamma(z):
                v,w=logs(tuple(sorted(z.items())))
                return (evaluate(a,v)+evaluate(b,w))%4
            G={}
            for i in range(10,20):
                digits=[gamma({0:1,i:x}) for x in range(1,4)]
                y,=[y for y in range(4) if digits==[2*trace(m(x,y)) for x in range(1,4)]]
                if y:G[19-i]=y
            V=prod(G,inv(J,10),10)
            assert V[0] and prod(J,V,10)==G
            exponent=(2*trace(prod(V,J,20).get(19,0))-gamma(V))%4
            ans.append(exponent)
        assert ans[0]==ans[1]
        yield h,p,l,ans[0]

def run(verbose=False):
    counts=Counter()
    for r,e,j in product(range(1,4),range(4),range(1,4)):
        bs=[]
        if r==1 and e in (0,1):
            for h,p,l in product(range(1,4),range(4),range(4)):
                if h!=j and p%2==trace(h) and l%2==trace(m(3,h)):bs.append((h,p,l))
        elif r!=1 and j==1:
            bs=[(1,2,3),(1,2,1)]
        if not bs:continue
        for h,p,l,v in mixed(r,e,j,bs):
            if r==1:
                c=m(h,sq(j))
                pred=(-line_arg(j,h,p,l,m(sq(c),j))+2*e*trace(m(c,j)))%4
            else:
                c=sq(r)
                pred=(2+2*trace(e)+l)%4
            if verbose or pred!=v:print(r,e,j,h,p,l,v,pred)
            counts[pred==v]+=1
    assert counts=={True:64}

if __name__=='__main__':
    run()
    print('64 mixed evaluations, both inducing character choices')
