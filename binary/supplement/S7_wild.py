"""Swan-seven arithmetic, non-octic rows. Binary series use bit i for prime^i."""
from functools import lru_cache
from itertools import product
from S6r_octic import deg,cut,mul,power,inv,root,fixed,norms,action,tensor,tate,tower_char


def deriv(a):return (a>>1)&int('55'*((a.bit_length()+7)//8+1),16)
def add(x,y):return [(a+b)%8 for a,b in zip(x,y)]
def subst(f,x,n):
    if not f:return 0
    # Compose by accumulating powers at the occupied degrees.
    y=0
    while f:
        a=deg(f)
        if a*deg(x)>=n:break
        y^=power(x,a,n)
        f&=f-1
    return y
def tunit(a,J):
    return tate([0]+a[1:],J,0)
def aschar(x,a):
    # AS(prime^-a) on a unit
    return 4*(mul(deriv(x),inv(x,a),a)>>(a-1))
def cyclic(A,T,m):
    # negative principal parts encoded as bit j = coefficient of pole order j.
    # A, T are reduced, AS first and second terms with pole max m and 2m.
    n=2*m+1
    def flip(x,h):
        return sum(1<<(h-i) for i in range(h+1) if (x>>i)&1)
    a=flip(A,m)
    t=flip(T,2*m)
    # dA=(sum odd terms of a) * x^{-m-1}
    da=a&int('55'*n,16)
    b=mul(a,da,n)
    tests=[]
    for j in range((m+1)//2,n):
        den=1^(1<<j)^(a<<(2*j-m))
        # residue from (A+T)dz + T z² dA + A² z dz + A z dA
        num=0
        if j%2:
            num^=((a<<m)^t)<<j
            num^=mul(a,a,n)<<(2*j)
        num^=b<<j
        num^=mul(t,da,n)<<(2*j-m)
        tests.append((den,4*(mul(num,inv(den,n),n)>>(2*m))))
    odd=list(range(1,n,2))
    masks=[2*(sum((A>>r)&1 for r in range(j,m+1,j))%2) for j in odd]
    out=[]
    for options in product((0,4),repeat=m):
        line=[0]*n
        for j,s,v in zip(odd,options,masks):line[j]=s+v
        for j in range(2,n,2):line[j]=2*line[j//2]%8
        if all(action(y,line)==v for y,v in tests):out.append(line)
    assert len(out)==2 and all((x+y)%8==0 for x,y in zip(*out))
    return out
def reduce_poles(a):
    h=0
    for j in range(a.bit_length()-1,1,-1):
        if j%2==0 and ((a>>j)&1):
            a^=(1<<j)^(1<<(j//2))
            h^=1<<(j//2)
    return a,h
def neg(y,d):
    return sum(1<<(d-i) for i in range(d+1) if (y>>i)&1)

@lru_cache(None)
def small(typ,e):
    n=80
    if typ=='I':
        z3=1<<3
        v=root(1^z3^(e<<6),-3,n)<<2
        lines=None
    else:
        v=fixed(lambda v:4^(power(v,3,n-1)<<1)^(power(v,5,n) if e else 0)^power(v,6,n),0)
        # X=z/v³ + e/v
        X=neg(power(v>>2,-3,20),5)^(neg(inv(v>>2,20),2) if e else 0)
        # Need X through positive order ten to reduce T=Xg+g² A
        Xs=power(v>>2,-3,30)^((inv(v>>2,30)<<3) if e else 0)
        A,g=reduce_poles(X)
        gs=neg(g,5)
        E=(Xs<<5)^mul(gs,gs,30)^(gs<<5)
        assert cut(E>>11,5)==0
        T=neg((mul(Xs,gs,30)<<10)^mul(mul(gs,gs,30),E,30),20)
        T,_=reduce_poles(T)
        lines=cyclic(A,T,5)
    u=power(v,3,n)
    dt=mul(deriv(u),inv(1^u,n),n)
    D=deg(dt)
    assert D==(8 if typ=='I' else 10)
    f=dt>>D
    # Norm table from quadratic over v. Argument z^-21 on the quadratic.
    return f,norms(v,7,21-D),lines
def small_line(typ,e,j,b,orient):
    J,nv,lines=small(typ,e)
    if typ=='I':
        a=tensor(norms(8,5,13),[0,j,2*j,4*b,4])
    else:
        be=tensor(norms(8,3,7),[0,2*j,4*j])
        a=add(lines[orient],tensor(nv,be))
    a[0]=0
    # Cubic and C comparison over M.
    base=tate(a,J,21-len(a))
    def ratio(sign,mode):
        t=tensor(norms(8,3,7),[0,2*sign,4*sign])
        h=[0]+[4*((5%i==0)^((mode==2) and i==1)) for i in range(1,7)]
        if mode:t=add(t,h)
        return (tate(add(a,tensor(nv,t)),J,21-len(a))-base)%8
    cub=ratio(0,1)
    mono=[(3*ratio(sign,0)+ratio(sign,2))%8 for sign in (1,-1)]
    return a,cub,*mono

def labels():
    for e,j,b in product((0,1),(1,3),(0,1)):yield 'I',e,j,b
    for e,k in product((0,1),range(4)):yield 'P',e,k,0

def basefield(e,n=140):
    def next_h(h):
        return mul(1^(1<<9)^(1<<12),power(h,-2,n+4),n+4)^(e<<4)
    h=fixed(next_h,1)
    g=power(h,-5,n+4)
    t=(g^1^(e<<4))>>4
    def next_pi(p):
        den=mul(subst(g,p,n),1^(e*p)^(p<<1),n)
        return mul(16^subst(t,p,n),inv(den,n),n)
    pi=fixed(next_pi,16)
    u=mul(power(pi,5,n),1^(e*pi)^(pi<<1),n)
    return pi,u
@lru_cache(None)
def Rfield(typ,d,e):
    # a³=rho, v³=u
    p,U=basefield(e)
    n=400
    pi=subst(p,8,n)
    u=subst(U,8,n)
    v=root(u>>60,3,n-60)<<20
    V=v>>20
    m=3 if typ=='I' else 5
    if m==3:
        F=power(V,-3,300)^(d<<60)
    else:
        F=power(V,-5,300)^((d*inv(V,300))<<80)^(1<<100)
    # y²+y=F/a^(20m), g removes all negative even poles
    A,g=reduce_poles(neg(F,20*m))
    j=A.bit_length()-1
    assert j==(15 if typ=='I' else 37)
    r=(j+1)//2
    D=(F^cut(F,20*m+1)^neg(A,20*m))>>(20*m-j)
    g0=neg(g,10*m)
    limit=440
    def update(a):
        num=4^(power(a,r,limit)<<1)
        return mul(num,inv(subst(D,a,limit),limit),limit)
    a=fixed(update,4)
    b=subst(g0,a,limit)^(power(a,10*m-r,limit)<<1)
    vi=subst(V,a,limit)
    if typ=='I':
        z=mul(power(a,10,limit),root(b,-3,limit),limit)
    else:
        z=mul(power(a,10,limit),mul(power(vi,3,limit),b,limit),limit)
    ui=subst(u,a,limit)
    pii=subst(pi,a,limit)
    assert (deg(ui),deg(pii),deg(z))==(120,24,20)
    vq=subst(v,a,limit)
    if typ=='I':
        s=power(z,3,limit)
        assert mul(ui,1^s^(d*power(s,2,limit)),limit)==power(s,2,limit)
    else:
        assert power(z,2,limit)^mul(power(vq,3,limit),z,limit)==vq^(d*power(vq,5,limit))^power(vq,6,limit)
    dt=mul(deriv(ui),inv(1^ui,limit),limit)
    t=deg(dt)
    assert t==(260 if typ=='I' else 282)
    length=420-t
    diff=mul(dt>>t,power(z>>20,-21,length),length)
    return diff,norms(z,13 if typ=='I' else 11,length),norms(pii,7,length)
def Rtest(typ,d,a,e):
    diff,nv,nl=Rfield(typ,d,e)
    base=tensor(nv,a)
    b=tunit(base,diff)
    out=[]
    for ori in (1,-1):
        t=tensor(nl,tower_char(e,ori))
        out.append((15*(tunit(add(base,t),diff)-b))%8)
    assert out[0]==out[1]
    return out[0]

from S7_lines import field as residue

def mulfield(a,b,k,n):
    out=[0]*n
    for i,x in enumerate(a[:n]):
        if x:
            for j,y in enumerate(b[:n-i]):
                if y:out[i+j]^=k.m[x][y]
    return out
def logsign(d,k,linear,n,x):
    c=[0]*n
    c[0]=k.inv[x[0]]
    for j in range(1,n):
        for i in range(1,min(len(x),j+1)):c[j]^=k.m[x[i]][c[j-i]]
        c[j]=k.m[c[j]][c[0]]
    dx=[x[j] if j%2 else 0 for j in range(1,len(x))]
    a=mulfield(c,dx,k,n)
    v=0
    for i in range(n):
        if linear>>i&1:v^=a[n-1-i]
    return 4*k.tr[k.m[d][v]]
def twist(a,f,d,linear,n,dt):
    k=residue(f)
    D=deg(dt)
    t=n-D
    assert t%2==0
    def ev(x):
        vals=(x+[0]*len(a))[:len(a)]
        return (action(k.norm(vals),a)+logsign(d,k,linear,n,x))%8
    Jinv=inv(dt>>D,t)
    g=[]
    for j in range(t-1,t//2-1,-1):
        values=[ev([1]+[0]*(j-1)+[1<<r]) for r in range(f)]
        y,=[y for y in range(k.q) if [4*k.tr[k.m[y][1<<r]] for r in range(f)]==values]
        g.append(y)
    V=mulfield(g,[(Jinv>>i)&1 for i in range(t)],k,t//2)
    phi=0
    for i,x in enumerate(V):
        if dt>>(n-1-i)&1:phi^=x
    return (4*k.tr[phi]-ev(V))%8

@lru_cache(None)
def smallup(typ,d):
    if typ=='I':
        u=mul(1<<6,inv(1^8^(d<<6),70),70)
    else:
        v=fixed(lambda v:4^(power(v,3,69)<<1)^(power(v,5,70) if d else 0)^power(v,6,70),0)
        u=power(v,3,70)
    G=mul(power(u>>6,-4,24),1^u,24)
    dt=mul(deriv(u),inv(1^u,24),24)
    return G,24,dt

def squat(a):
    return sum(((a>>(2*i))&1)<<i for i in range(a.bit_length()//2+1))
@lru_cache(None)
def big(e,f):
    n=480
    base=1^(f<<36)^(e<<40)
    E=power(base,20,n+104)
    b=power(squat(base),5,n)
    def hh(h):
        tail=E^power(h,20,n+104)
        assert cut(tail,196)==0
        z=1^(1<<49)^(1<<56)^((e*power(h,2,n))<<40)
        if f:z^=(b<<36)^(tail>>104)
        return root(z,7,n)
    h=fixed(hh,base)
    X=(1<<153)^(e*power(h,2,320)<<144)
    if f:X^=(b<<140)^power(h,20,320)
    X=cut(X,320)
    x=(1<<13)^(f*b)
    assert cut(power(x,8,240)^(x<<140)^(power(h,7,240)<<104)^
               (e*power(h,2,240)<<144)^(f*power(h,20,240))^(1<<160),240)==0
    A,g=reduce_poles(neg(X,160))
    assert deg(neg(A,160))==153
    gs=neg(g,80)
    E=X^mul(gs,gs,320)^(gs<<80)
    assert cut(E>>161,7)==0
    T=(mul(X,gs,320)<<80)^mul(mul(gs,gs,320),E,320)
    T^=(e*power(h,9,320)<<248)^(f*power(h,27,320)<<104)
    B,_=reduce_poles(neg(T,320))
    assert B.bit_length()<=15
    lines=cyclic(A,B,7)
    dt=mul(deriv(h),inv(h,72),72)
    assert deg(dt)==48
    return lines,power(h,9,72),72,dt


from S7_lines import probes,split,matrices

@lru_cache(None)
def all_lines(a,data):
    return tuple(twist(a,f,d,*data) for f,d,F in probes())
def dual_label(vals):
    M,=[m for m in matrices() if all(v==split(m)[F] for v,(_,_,F) in zip(vals,probes()))]
    return M
def rows():
    for lab in labels():
        typ,d,j,b=lab
        i=(2*j+4*(d+b) if typ=='I' else 4*j)%8
        vals=[]
        for ori in (0,1):
            a,c,p,m=small_line(*lab,ori)
            r,t=(Rtest(*lab[:2],a,e) for e in (0,1))
            assert (c,p,m,r,t)==((4,0,0,4,4) if typ=='I' else (4,4,4,0,0))
            raw=all_lines(tuple(a),smallup(typ,d))
            adj=tuple((3*x+f*i)%8 for x,(f,_,_) in zip(raw,probes()))
            vals.append(adj)
        assert vals[0]==vals[1]
        mat=dual_label(vals[0])
        expected=((0,1,1,(4-j+2*j*b+4*d)%8,4*d) if typ=='I'
                  else (0,1,0,(2*j+4*d*(1-j))%8,4*((d+j)%2)))
        assert mat==expected
        _,B,C,U,V=mat
        assert i==(-2*B*U-C*V)%8
        yield lab,mat,{F:v for v,(_,_,F) in zip(vals[0],probes())}
    for e,f in product(range(2),repeat=2):
        lines,*data=big(e,f)
        V=[all_lines(tuple(a),tuple(data)) for a in lines]
        assert V[0]==V[1]
        mat=dual_label(V[0])
        assert mat==(0,0,0,4*e,4*f)
        yield ('H',e,f),mat,{F:v for v,(_,_,F) in zip(V[0],probes())}
if __name__=='__main__':
    out=list(rows())
    assert len(out)==len({x[1] for x in out})==20
    for entry in out:print(*entry)
