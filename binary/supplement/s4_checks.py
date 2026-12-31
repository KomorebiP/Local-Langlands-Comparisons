"""Finite checks for the proposed binary Swan-four comparison. Standard library only."""
from itertools import product, combinations
from collections import Counter
from fractions import Fraction as Q
from math import ceil, gcd
import sys, json, csv

def check(ok, tag):
    if not ok:
        raise ValueError(tag)

# F16 = F2[g]/(g^4+g+1), packed little-endian. Elements of F4 are 0,1,g^5,g^10.
def mul(x,y):
    z=0
    while y:
        if y&1: z ^= x
        x <<= 1
        if x&16: x ^= 19
        y >>= 1
    return z
def power(x,m):
    z=1
    for _ in range(m): z=mul(x,z)
    return z
g=[power(2,i) for i in range(15)]
check(len(set(g))==15 and mul(g[-1],2)==1,'generator')
def sq(x):return mul(x,x)
def tr(x):return x^sq(x)^power(x,4)^power(x,8)
def inv(x):
    check(x!=0,'inverse')
    return power(x,14)
def sym(a):
    b=[a,sq(a),power(a,4),power(a,8)]
    v=0
    for x,y in combinations(b,2):v ^= mul(x,y)
    return tr(a),v
def orbit(x,fn):
    v=[x]
    while fn(v[-1])!=x:v.append(fn(v[-1]))
    return v

# Independent expansion of a norm modulo w^3; also check the disjoint quartic digit.
def finite():
    checks=0
    for a in g:
        u=[1,0,0]
        x=a
        for _ in range(4):
            u=[1,u[1]^x,u[2]^mul(u[1],x)]
            x=sq(x)
        check(tuple(u[1:])==sym(a) and set(u)<={0,1},'norm')
        if a==1:continue
        z=inv(a^1)
        check(tr(z)==tr(sq(z)),'P digit')
        for j in range(15):
            for d in [1,g[5],g[10]]:
                if a==d:continue
                # For d in F4, evaluate norm of a+d and conjugate contribution at d^2.
                if d!=1:
                    h=a^d
                    v=mul(h,power(h,4))
                    check((g.index(v)*j-5*(g.index(h)*j))%15==0,'residue norm')
                check((2*((8*j)%15)*g.index(a^d)-j*g.index(a^d))%15==0,'square root')
                checks+=1
    fixed=[h for h in g if all(tr(mul(h,inv(a^1)))==tr(mul(h,inv(sq(a)^1))) for a in g if a!=1)]
    check(fixed==[1],'Frobenius rigidity')
    # The top and next polar lengths for the simultaneous quaternion expansion.
    terms=Counter(1+2**abs(2*i-2*j-1) for i,j in product(range(6),repeat=2))
    check(terms[2049]==1 and terms[513]==3 and max(terms)==2049,'poles')
    count=0
    for d in [1,g[5],g[10]]:
        pairs=[(a,b) for a,b in combinations(g,2) if a^b==d and {power(a,4),power(b,4)}=={a,b}]
        check(len(pairs)==3,'pairs per sum')
        for (a,b),(x,y) in combinations(pairs,2):
            z=power(a,3)^power(b,3)^power(x,3)^power(y,3)
            check(z==mul(d,mul(a,b)^mul(x,y))!=0,'second digit')
            count+=1
    # All 8 terms, exact Gaussian integer units.
    for j in range(4):
        h=sum((1j)**(-j*(x+2*y))*(-1)**(z+x*y+1+x+y+z) for x,y,z in product(range(2),repeat=3))
        check(h==4*((1j)**j if j%2==0 else -1),'octic Tate sum')
    for y in (Q(2,3),Q(3,4),Q(1)):
        for j in range(1,9):
            b=j//2
            check((j-Q(1,2))*y>=b,'weak bound')
            check(((j-Q(1,2))*y==b)==(y==Q(2,3) and j==2),'weak equality')
            if j>=2:
                check(((j-1)*y<=b)==(j==2 or (y==Q(2,3) and j==4)),'reverse')
        for i in range(1,5):
            check(ceil(i*y)-Q(i,2)>=Q(1,2),'forward')
    return dict(norm_digits=len(g),disjoint_checks=checks,quartic_nonzero_fixed_coefficients=fixed,
                equal_sum_pair_checks=count,polar_counts=dict(terms),octic_sums=4)

# Laurent chain arithmetic over F2. A mask is indexed by the source column.
def add(a,b):
    out=a.copy()
    for n,x in b.items():out[n]=out.get(n,0)^x
    return {j:v for j,v in out.items() if v}
def rot(x,n):
    n%=8
    return ((x>>n)|(x<<(8-n)))&255
def prod(a,b):
    out={}
    for i,x in a.items():
        for j,y in b.items():out=add(out,{i+j:rot(x,j)&y})
    return out
def powm(b,n):
    z={0:255}
    for _ in range(n):z=prod(z,b)
    return z
def digits(x,i,n=4):return [x.get(j,0) for j in range(i,i+n)]
def masks():
    for eps in [0,1]:
        b={-4:255,-3:15,-2:eps}
        h=add(prod({8:255},powm(b,2)),{0:255})
        check(digits(h,1)==[[255,8,0,0],[255,25,8,0]][eps],'A rho')
        check(digits(prod(b,powm(h,4)),1)==[[255,8,0,0],[0,255,149,12]][eps],'A g')
        check(prod(b,powm(h,2)).get(0,0).bit_count()%2==eps,'A theta square')
    b={-4:255,-2:15,-1:3}
    h=add(prod({8:255},powm(b,2)),{0:255})
    t=add(powm(h,2),prod({8:255},b))
    check(digits(t,5,3)==[255,34,143],'C tau')
    v=prod(powm(b,5),powm(t,4))
    check(digits(v,1)==[255,221,196,191],'C g')
    q=qi={0:255}
    for j in range(4):
        m={0:255,1:17<<j}
        q,qi=prod(q,m),prod(m,qi)
    check(digits(q,1)==[255,136,0,0] and digits(prod(v,qi),1)==[0,85,110,136],'C shear')
    H=[17*x for x in range(16)]
    keep=[x for x in range(256) if all((rot(x,2)&h).bit_count()%2==0 for h in H)]
    check(keep==H,'Fourier annihilator')
    return dict(annihilator=keep,quartic_masks=digits(v,1),shear=digits(prod(v,qi),1))

def table():
    rows=[]
    def enter(t,name,sw,scope,st=None,ph=None):
        check(all(x%t==0 for x in sw),('shift divisibility',name))
        check(any(gcd(u//t,8//t)==1 for u in [*sw,4]),('orientation',name))
        for m in range(8//t):
            root='' if st is None else (st+60*m)%120
            rows.append((name,t,m,*sw,root,scope,*(ph or ['']*5)))
    enter(1,'J',(5,10,16,12),'full',0)
    enter(1,'Q',(6,12,16,11),'full',60)
    for j in range(4):
        # lambda(1+u)=i^j and initial z=exp(2*pi*i*j/32)
        s=30*j if j%2==0 else 60
        enter(1,'M'+str(j),(7,14,16,14),'full',s+15*j)
    # F4 pair labels are log_g; tame twist exponent on c=g^5 is mod 3.
    seen=set()
    for i,l in combinations(range(15),2):
        a,b=g[i],g[l]
        if {power(a,4),power(b,4)}!={a,b}:continue
        for j in range(3):
            orb=orbit((i,l,j),lambda z:(*sorted((2*z[0]%15,2*z[1]%15)),2*z[2]%3))
            if len(orb)!=2 or min(orb) in seen:continue
            seen.add(min(orb))
            if a^b!=1:tag,sw='III',(8,16,14,16)
            elif sq(sq(a))!=a:tag,sw='II',(6,12,16,12)
            else:tag,sw='I',(6,12,16,10)
            enter(2,f'{tag}.{i}.{l}.{j}',sw,'full',0 if tag=='I' else (90*(power(a,4)!=a)-80*j*(g.index(a^b)//5)))
    # F16 simultaneous Frobenius orbits. xi(g) = e^(2*pi*i*j/15).
    seen=set()
    for i,j in product(range(15),repeat=2):
        orb=orbit((i,j),lambda v:(2*v[0]%15,2*v[1]%15))
        if len(orb)!=4 or min(orb) in seen:continue
        seen.add(min(orb))
        a=g[i]
        f=len(orbit(a,sq))
        sw={1:(4,8,16,12),2:(8,16,12,16),4:(8,16,16,16)}[f]
        tr1,tr2=sym(a)
        pp='' if a==1 else (-16*j*g.index(a^1)+60*tr(inv(a^1)))%120
        # W(X) at b=xi^(1/2)(a), fifth optional column is P at its orthogonal lift.
        enter(4,f'F{f}.{i}.{j}',sw,'full',-8*8*j*i,
              [(-1)**tr(inv(a)),tr1,tr2,(-1)**tr1,pp])
    counts=Counter(x[1] for x in rows)
    check(counts=={1:48,2:52,4:108} and len(set(x[0] for x in rows))==73,'census')
    check(Counter(x[8] for x in rows)=={'full':208},'scopes')
    return rows

def interior_checks():
    # F4096 polynomial basis. Verify primitivity by a full multiplicative cycle.
    for polynomial in (0x1053,0x1069,0x107b):
        exp=[]
        h=1
        for _ in range(4095):
            exp.append(h)
            h <<= 1
            if h&4096:h ^= polynomial
        if len(set(exp))==4095 and h==1:break
    check(len(set(exp))==4095 and h==1,'large field')
    log={x:i for i,x in enumerate(exp)}
    def pw(x,m):return exp[(log[x]*m)%4095] if x else 0
    def m(x,y):return exp[(log[x]+log[y])%4095] if x and y else 0
    def trace(x):
        y=0
        for i in range(6):y ^= pw(x,2**i)
        check(y in (0,1),'absolute trace')
        return y
    k=[0]+exp[::65]
    v=exp[::273]
    sums=[]
    for a,b in combinations(v,2):
        if {pw(a,4),pw(b,4)}!={a,b}:continue
        d=a^b
        p=exp[log[a]//3]
        q=exp[log[b]//3] if pw(a,4)==a else pw(p,64)
        check(pw(p,3)==a and pw(q,3)==b,'cube root')
        h=p^q
        R=pw(m(p,pw(h,-1)),1024)
        e=pw(R,2)^1^pw(R,4)
        check(h in k and e in k and m(pw(h,6),pw(e,4))==pw(d,2),'ninth pole')
        total=sum((-1)**trace(m(e,y)^m(pw(x,4)^m(x,y),pw(h,-2))) for x,y in product(k,repeat=2))
        check(total==64*(-1)**trace(d),'cubic phase')
        sums.append(total//64)
    check(len(sums)==9,'cubic count')
    # Explicit determinant with z^4=h(z^3+1), h^3=0, over F4.
    from itertools import permutations
    def pm(a,b):
        return (mul(a[0],b[0]),mul(a[0],b[1])^mul(a[1],b[0]),mul(a[0],b[2])^mul(a[1],b[1])^mul(a[2],b[0]))
    def plus(a,b):return tuple(x^y for x,y in zip(a,b))
    one=(1,0,0)
    zero=(0,0,0)
    z=[[one if i==j else zero for j in range(4)] for i in range(4)]
    for i in range(4,7):
        z.append([pm((0,1,0),plus(a,b)) for a,b in zip(z[i-1],z[i-4])])
    k4=[0,1,g[5],g[10]]
    for x,y in product(k4,repeat=2):
        mat=[[plus(z[i][j],plus(pm((x,0,0),z[i+2][j]),pm((y,0,0),z[i+3][j]))) for j in range(4)] for i in range(4)]
        det=zero
        for perm in permutations(range(4)):
            t=one
            for i,j in enumerate(perm):t=pm(t,mat[i][j])
            det=plus(det,t)
        check(det==(1,0,power(x,4)^x^mul(x,y)),'quartic norm')
    # Trace signs from the two disjoint probes. Radical of the semilinear
    # summand with coordinates x_i Frobenius-semilinear in period four.
    sizes=[]
    for s in k4[1:]:
        labels=set()
        d=sq(s)
        for p in k4[1:]:
            labels.add(tuple(((m0:=mul(mul(s,sq(p)),inv(d^j)))^sq(m0)) for j in k4[1:] if j!=d))
        check(len(labels)==3,'two probes')
        def pair(x,y):
            u=0
            for i in range(4):u^=mul(s,mul(x[(i+1)%4],sq(y[i])))
            return u^sq(u)
        basis=[tuple(a if i==j else 0 for i in range(4)) for j in range(4) for a in k4[1:3]]
        rad=[x for x in product(k4,repeat=4) if all(pair(x,y)==pair(y,x) for y in basis)]
        check(len(rad)==(16 if s==1 else 1),'radical size')
        check(all(pair(x,y)==0 for x,y in product(rad,repeat=2)),'isotropic radical')
        sizes.append(len(rad))
    return dict(polynomial=hex(polynomial),cubic_sums=sums,cubic_terms=9*64**2,
                norm_determinants=16,semilinear_radicals=sizes)

def main():
    rows=table()
    cols=['orbit','torsion','shift','sw_D','sw_Bstar','sw_Bi','sw_P','W120','scope','cubic_low_sign','A1','A2','R1_sign','P120_disjoint']
    stats=dict(columns=cols,rows=rows,finite=finite(),masks=masks(),interior=interior_checks())
    if sys.argv[1:]==['--csv']:
        w=csv.writer(sys.stdout,lineterminator='\n')
        w.writerow(cols)
        w.writerows(rows)
    else:
        print(json.dumps(stats,indent=2))
if __name__=='__main__':main()
