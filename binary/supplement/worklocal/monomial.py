"""Direct arithmetic calculation by Tate sums. No table of signs is an input."""
from fractions import Fraction
from itertools import product
from functools import lru_cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'worknine'))
from check_nine import coord, g, times, inv, check
from check_local import columns

# Power sums of a monic integral polynomial (ascending coefficients).
def powers(p,n):
    d=len(p)-1
    t=[d]
    for j in range(1,n+1):
        t.append(-sum(p[d-i]*t[j-i] for i in range(1,min(j,d+1)))
                 -(j*p[d-j] if j<=d else 0))
    return t

@lru_cache(None)
def symmetric(p,j):
    # Coefficients of prod_i(1 + root_i^j Z)
    d=len(p)-1
    t=powers(p,j*d)
    a=[1]
    for k in range(1,d+1):
        z=sum((-1)**(i+1)*t[i*j]*a[k-i] for i in range(1,k+1))
        check(z%k==0)
        a.append(z//k)
    return a

def bits(x):
    return tuple(int(a) for a in bin(x)[2:][::-1])
def first(g):
    return min(i for i in g if i%2)
def poly(e,g):
    return tuple([2]+[2*(j in g) for j in range(1,e)]+[1])
def shift(p):
    return (0,)+p
def product_poly(x,y):
    r=[0]*(len(x)+len(y)-1)
    for i,a in enumerate(x):
        for j,b in enumerate(y):
            r[i+j]+=a*b
    return tuple(r)
def reduce_poly(v,p):
    v=list(v)
    d=len(p)-1
    v.extend([0]*max(0,d-len(v)))
    while len(v)>d:
        z=v.pop()
        for i in range(d):
            v[len(v)-d+i]-=p[i]*z
    return tuple(v)
def trace(p,v):
    return sum(x*y for x,y in zip(v,powers(p,len(v)-1)))
def alpha_unit(v):
    # On U^1 mod U^9, b^8=-2P(b) gives 2=b^8 mod b^9.
    check(v[0]%2)
    return (sum((a%2)<<i for i,a in enumerate(v)) ^ (((v[0]-1)//2%2)<<8))%512
def scalar_norm(p,x):
    mat=[reduce_poly((0,)*i+x,p) for i in range(len(p)-1)]
    def det(a):
        if not a: return 1
        return sum((-1)**j*z*det([r[:j]+r[j+1:] for r in a[1:]]) for j,z in enumerate(a[0]))
    return det(mat)

def high_unit(p,u,br):
    check(u[0]%2==1 and all(not (v%2) for v in u[1:]))
    a=tuple((v-(j==0))//2 for j,v in enumerate(u))
    if br==1:
        inverse=tuple(-v for v in p[1:])
        return (8*trace(p,product_poly(inverse,a)))%16
    t=reduce_poly(product_poly(a,a),p)
    return (4*trace(p,shift(tuple(i-j for i,j in zip(a,t)))))%16

@lru_cache(None)
def unram_norm(g,p,j,x):
    out=[0]*(8*(len(x)-1)+1)
    z=(1,)
    for a in symmetric(poly(8,g),j):
        for k,v in enumerate(z):
            out[k]+=a*v
        z=product_poly(z,x)
    return reduce_poly(out,p)

@lru_cache(None)
def down_unit(p,j,x):
    if not j:
        return alpha_unit([scalar_norm(p,x)])
    c=symmetric(p,x.index(1))
    z=[0]*(j*(len(c)-1)+1)
    for i,t in enumerate(c):z[i*j]=t
    return alpha_unit(z)

def rm(x,y):
    a,b,c=x
    d,e,f=y
    return ((a*d+2*b*f+2*c*e)%8,(a*e+b*d+2*c*f)%8,(a*f+b*e+c*d)%8)
def ra(x,y):
    return tuple((a+b)%8 for a,b in zip(x,y))
def rn(x):
    return tuple(-a%8 for a in x)
zero,one,rho=(0,0,0),(1,0,0),(0,1,0)
def ru(x):
    return (x[0]%8,x[1]%4,x[2]%4)
@lru_cache(None)
def cubic_units():
    tab={}
    for i,j,k,l in product(range(8),range(2),range(2),range(2)):
        v=one
        for h,x in zip((i,j,k,l),((1,1,0),(3,0,0),(1,0,2),(5,0,0))):
            for _ in range(h):v=rm(v,x)
        tab[ru(v)]=(i,j,k,l)
    check(len(tab)==64)
    return tab
def rel_norm(mat):
    S={0:one}
    for row in mat:
        n={}
        for mask,coef in S.items():
            for j,v in enumerate(row):
                if mask>>j&1: continue
                k=mask|(1<<j)
                t=rm(coef,v)
                if (mask>>j).bit_count()%2:t=rn(t)
                n[k]=ra(n.get(k,zero),t)
        S=n
    return S[255]

@lru_cache(None)
def cubic_norm(g,j):
    # c^3=b, c^8=-pi*P(c^3)^(1/3). Work modulo pi^9.
    co=[1]
    for k in range(1,24):
        x=-sum(co[l]*co[m]*co[k-l-m] for l in range(k) for m in range(k)
               if 0<=k-l-m<k)
        co.append((x+(k in g))*3%8)
    @lru_cache(None)
    def mon(d,level):
        if level>=9 or d+8*level>=72:return (zero,)*8
        if d<8:return tuple(one if i==d else zero for i in range(8))
        out=[zero]*8
        for k,a in enumerate(co):
            if not a:continue
            z=mon(d-8+3*k,level+1)
            for i in range(8):
                out[i]=ra(out[i],rm((0,-a,0),z[i]))
        return tuple(out)
    mat=[[ra(x,y) for x,y in zip(mon(k,0),mon(k+j,0))] for k in range(8)]
    return cubic_units()[ru(rel_norm(mat))]

def value(g,p,br,label,j,x):
    if not p:
        if not j:return (1,0)
        v=1+(1<<j)
        if j%3==0:
            y=1+(1<<(j//3))
            v=times(y,times(y,y,9),9)
        i,_,k,_=cubic_norm(g,j)
        return v%512,(2*i*label+8*k*(br==5))%16
    return (down_unit(p,j,x),high_unit(p,unram_norm(g,p,j,x),br) if j else 0)

@lru_cache(None)
def data(g,p,br,label,m):
    # j=0 gives the coefficient unit itself, j>0 the generator 1+x*c^j.
    n=len(p)-1 if p else 1
    q=2**n
    f=p or (1,1)
    e,G=(8,first(g)) if p else (24,3*first(g))
    F=poly(e,g if p else tuple(3*i for i in g))
    h=m+G
    # conductor exponent 1-G of the trace additive character, multiplier c^(-h)
    tr=dict(enumerate(powers(F,e)))
    for i in range(1,h+1):
        tr[-i]=-Fraction(tr[e-i],2)-sum(tr[j-i] for j in range(1,e) if F[j])
    tc=[]
    for i in range(m+1):
        v=8*tr[i-h]
        check(int(v)==v)
        tc.append(int(v)%16)
    tu=powers(f,2*n)
    # vector entries are coefficients of c^j, each expressed in the s basis
    def psi(v,k=0,i=0):
        return sum(tc[j+k]*sum(x[a]*tu[a+i] for a in range(n))
                   for j,x in v.items() if j+k<=m)%16
    vals={}; reps={}
    for i in range(1,q):
        x=tuple((i>>j)&1 for j in range(n))
        reps[0,i]={0:x}
        vals[0,i]=value(g,p,br,label,0,x)
    for j in range(1,m+1):
        for i in range(n):
            x=(0,)*i+(1,)
            vals[j,i]=value(g,p,br,label,j,x)
    # Multiply by the basis-coordinate increments without carrying in c.
    @lru_cache(None)
    def scale(x,i):
        return reduce_poly((0,)*i+x,f)
    def add(v,j,i):
        w=v.copy()
        for k,x in v.items():
            if k+j>m:continue
            y=scale(x,i)
            if k+j in w:y=tuple(a+b for a,b in zip(w[k+j],y))
            w[k+j]=y
        return w
    return q,n,psi,vals,reps,add

def tate(g,p,br,label,m,alpha,high):
    q,n,psi,vals,reps,add=data(g,p,br,label,m)
    def char(j,i):
        a,z=vals[j,i]
        return ((alpha[a] if alpha else 0)+(z if high else 0))%16
    l=m//2+1
    r=m+1-l
    # Select one stationary unit digit at a time. Test against 1+s^i*c^(m-k).
    v=None
    weight=0
    for k in range(r):
        candidates=[]
        for x in range(0 if k else 1,q):
            if not k:w,z=reps[0,x],char(0,x)
            else:
                w,z=v,weight
                for i in range(n):
                    if x>>i&1:w,z=add(w,k,i),z+char(k,i)
            if all(psi(w,m-k,i)==char(m-k,i) for i in range(n)):
                candidates.append((w,z))
        if len(candidates)!=1:raise ValueError(('stationarity',g,p,br,label,m,k,len(candidates)))
        v,weight=candidates[0]
    t=[0]*8
    for x in range(q if l>r else 1):
        w,z=v,weight
        for i in range(n):
            if x>>i&1:w,z=add(w,r,i),z+char(r,i)
        phase=(psi(w)-z)%16
        t[phase%8]+=1 if phase<8 else -1
    check(sum(x*x for x in t)==(q if l>r else 1))
    return t

def quotient(a,b):
    tmp=b
    for i in range(16):
        if a==tmp:return i
        tmp=[-tmp[-1]]+tmp[:-1]
    raise ValueError(('phase',a,b))

def alphas(g):
    # The break j=9-first(g) is even. Partition characters by their last digit.
    m=9-first(g)
    js=list(range(1,m+1,2))
    orders=[2**((m//j).bit_length()) for j in js]
    tab={}
    for a in product(*(range(t) for t in orders)):
        v=1
        for j,k in zip(js,a):
            for _ in range(k):v=times(v,1+(1<<j),m+1)
        tab[v]=a
    check(len(tab)==2**m)
    for a in product(*(range(t) for t in orders)):
        d={v:sum(i*j*16//w for i,j,w in zip(a,k,orders))%16 for v,k in tab.items()}
        if d[1+(1<<m)]==8:
            yield {v:d[v%(1<<(m+1))] for v in range(1,512,2)}

def readings(g,alpha):
    m=9-first(g)
    out=[]
    for label in [3,7,11,13]:
        p=bits(label)
        a=tate(g,p,1,label,m,alpha,True)
        b=tate(g,p,1,label,m,alpha,False)
        out.append(quotient(a,b))
    return tuple(out)

def test(g,alpha,c):
    kind,n,br,label=c
    p=bits(label) if kind=='line' else ()
    m=8*br-first(g) if p else 8*br-3*first(g)
    delta=alpha[times(257,inv(1+sum(1<<j for j in g)),9)]
    sw=br*n if p else br
    a=tate(g,p,br,label,m,alpha,True)
    b=tate(g,p,br,label,m,None,True)
    return (quotient(a,b)-delta*sw)%16


def polynomial(g):
    return 1+sum(1<<i for i in g)

def fields():
    return [(1,),(3,),(2,3),(2,3,4),(5,),(4,5),(7,),(4,7),(6,7),(4,6,7)]

def geometry(f):
    # Minimum coefficient valuation at each power of the increment.
    # Contributions have different residues modulo eight.
    from math import comb
    def v2(x):
        return (x&-x).bit_length()-1
    vals=[]
    for i in range(1,9):
        vals.append(min(j-i+8*(v2(comb(j,i))+(j!=8)) for j in f+(8,) if j>=i))
    check(vals[0]==7+first(f))
    t=max(Fraction(vals[0]-vals[j],j) for j in range(1,8))
    last=(vals[0]+t)/8-1
    check(last<=1 and (last==1)==(first(f)==7))
    return last

def compare():
    import csv, io
    from lower_values import expected
    from check_local import enumerate_cases
    cols=columns()
    X={tuple(h[x] for x in (3,7,11,13)):h for h in coord(9)}
    check(len(X)==256)
    seen=set()
    out=io.StringIO()
    w=csv.writer(out,lineterminator='\n')
    w.writerow(['P_mask','inducing_index','A','H1','H3','H5','H7','H9',
                'test','kind','degree','break_upstairs','label','raw','permutation','actual','predicted'])
    count=0
    negative_control=0
    for f in fields():
        before=len(seen)
        p=polynomial(f)
        perm=1 if first(f)<7 else 129+16*(6 in f)+64*(4 in f)
        last=geometry(f)
        inputs=list(alphas(f))
        for i,a in enumerate(inputs):
            key=readings(f,a)
            h=X[key]
            row=tuple(h[1+(1<<j)] for j in (1,3,5,7,9))
            seen.add(row)
            mask=sum(1<<j for j in range(5) if h[1+(1<<(9-j))])
            for k,c in enumerate(cols,1):
                raw=test(f,a,c)
                corr=expected(perm,*c)
                actual=(raw+corr)%16
                pred=expected(mask,*c)
                if actual!=pred:raise ValueError((f,i,row,c,raw,corr,actual,pred))
                negative_control+=int(raw!=pred)
                w.writerow([p,i,mask,*row,k,*c,raw,corr,actual,pred])
                count+=1
        print(f'P={p} last={last} lines={len(inputs)} new={len(seen)-before} total={len(seen)}')
    check(len(seen)==212 and count==2728)
    print('PASS',count,'comparisons with repetitions.',negative_control,'fail if the permutation contribution is dropped.')
    check(negative_control==8)
    for c in cols:
        check(expected(65,*c)==0 and expected(1,*c)==0)
        check(expected(17,*c)==(8 if c[2]==4 else 0))
    from check_nine import bit
    def twin_mask(p):
        z=0
        for i in range(9,-1,-1):
            z=times(z,times(2,inv(3)))^bit(p,i)
        return z
    def Hrow(h):
        return tuple(h[g(j)] for j in (1,3,5,7,9))
    twin={Hrow(h):tuple(h[twin_mask(g(j))] for j in (1,3,5,7,9)) for h in X.values()}
    for v in seen:
        check(twin[v] in seen)
        check(all(tuple(z*j%16 for z in v) in seen for j in range(1,16,2)))
    extra={v for v in twin if twin[v]==v and v not in seen}
    check(len(extra)==6 and all(v[3]==0 and v[0]%8==v[1]%8==0 for v in extra))
    check({v[0]+4*v[1]+8*v[2] for v in extra}=={8,40,64,72,96,104})
    leftover=set(twin)-seen-extra
    def group(v):
        u,j,k,l,t=v
        check(u%2==0 and j%8==0 and t==8)
        if l==8:return 1
        check(l==0 and u%8==4)
        return 2
    check(sum(group(v)==1 for v in leftover)==32 and len(leftover)==38)
    for v in leftover:
        check(twin[v] in leftover and group(twin[v])==group(v))
        check(all(tuple(z*j%16 for z in v) in leftover for j in range(1,16,2)))
    print('PASS partition into 32 quartic labels and 6 weak candidates. See corrected section 15.4.')
    cases=enumerate_cases()
    unresolved=io.StringIO()
    w=csv.writer(unresolved,lineterminator='\n')
    reader=csv.reader(io.StringIO(cases.decode()))
    residual=io.StringIO()
    final=csv.writer(residual,lineterminator='\n')
    header=next(reader)
    w.writerow(header)
    final.writerow(header)
    from collections import Counter
    sizes=Counter()
    labels=set()
    pairs=0
    n=external=0
    for r in reader:
        if tuple(map(int,r[:5])) in seen: continue
        w.writerow(r)
        n+=1
        external+=1-int(r[5])
        if int(r[5])==0:
            final.writerow(r)
            labels.add(tuple(r[:5]))
            sizes[int(r[8])]+=1
            pairs+=int(r[-1])
        else:
            check(tuple(map(int,r[:5])) in extra)
    check(pairs==38*11 and len(labels)==11 and sizes=={2:77,4:15,5:22})
    check(n==174 and external==114)
    print('PASS 212 families from the inducing fields.',n,'comparisons after Tate sums.')
    print('PASS quadratic digit products, six extra labels. 218 covered, 38 left.',external,'comparisons.',pairs,'pairs.')
    return {'local_cases.csv':cases,'tate.csv':out.getvalue().encode(),
            'after_tate.csv':unresolved.getvalue().encode(), 'remaining.csv':residual.getvalue().encode()}

if __name__=='__main__':
    for name,data0 in compare().items():
        dst=Path(__file__).with_name(name)
        if '--write' in sys.argv: dst.write_bytes(data0)
        else:check(dst.read_bytes()==data0)

