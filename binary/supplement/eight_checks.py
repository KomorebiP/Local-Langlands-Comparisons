"""Exact finite checks for the binary rank-eight draft. Standard library only."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter
import json

def check(ok, message):
    if not ok:
        raise ValueError(message)

def parity(x):
    return x.bit_count() % 2

def sign(x):
    return 1 - 2 * (x % 2)

V = [x for x in range(16) if parity(x)]
d = len(V)
def matrix(f):
    return [[f(u,v) for v in V] for u in V]
I = matrix(lambda u,v: int(u==v))
def scale(m,k):
    return [[k*x for x in row] for row in m]
def mul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def tr(a):
    return list(map(list,zip(*a)))
def shift(v):
    return 2*(v%8) + v//8
B = matrix(lambda u,v: int(u==shift(v))*sign(v))
# A_i in the odd-string basis, column vector convention.
ops = []
for j in range(4):
    mask = (1<<j) ^ (1<<((j+1)%4))
    ops.append(matrix(lambda u,v: int(u==v)*sign(v>>j)))
    ops.append(matrix(lambda u,v: int(u==v^mask)*sign(j==0)))
for j in range(8):
    check(mul(ops[j],ops[j])==I, "involution")
    for k in range(8):
        check(mul(ops[j],ops[k])==scale(mul(ops[k],ops[j]),sign((j-k)%8 in (1,7))),"commutator")
for start in (0,1):
    p = I
    for op in ops[start::2]:
        p=mul(p,op)
    check(p==scale(I,-1),"radical sign")
# Build T directly by the odd-generator column recurrence.
cols={1:[1]*d}
queue=[1]
while queue:
    v=queue.pop()
    for j in range(4):
        w=v^(1<<j)^(1<<((j+1)%4))
        col=[x*sign((u>>((j+1)%4))+(j==0)) for x,u in zip(cols[v],V)]
        if w not in cols:
            cols[w]=col
            queue.append(w)
        check(cols[w]==col,"column recurrence")
T=tr([cols[v] for v in V])
check(mul(T,tr(T))==scale(I,d),"orthogonality")
for j in range(8):
    check(mul(T,ops[j])==mul(ops[(j+1)%8],T),"rotation")
T2=mul(T,T)
check(T2==scale(B,-d),"T square")
T4=mul(T2,T2)
check(mul(T4,T4)==scale(I,-d**4),"central sign")
# Multiply in index order, not the even/odd factorization of the proof.
total=scale(I,0)
for digits in product((0,1),repeat=8):
    word=I
    for j,b in enumerate(digits):
        if b:
            word=mul(word,ops[j])
    # Only the wraparound pair contributes a cocycle in ascending order.
    inv=scale(tr(word),sign(digits[0]*digits[7]))
    total=[[a+b for a,b in zip(row,s)] for row,s in zip(total,inv)]
check(mul(total,T2)==scale(I,-16*d),"root sign")

# Norm of 1+Z*tau^11 over tau^4+p^3*tau+D, polynomial arithmetic mod 2.
# Monomials (exponent of p, D, Z), omit p-order at least 7 using ord D=1.
from itertools import permutations
def pmul(x,y):
    out=set()
    for (i,j,k),(u,v,w) in product(x,y):
        if i+j+u+v<7:
            out^={(i+u,j+v,k+w)}
    return out
one={(0,0,0)}
def tau_step(c):
    return [pmul(c[3],{(0,1,0)}), c[0]^pmul(c[3],{(3,0,0)}), c[1], c[2]]
M=[]
for i in range(4):
    c=[set() for _ in range(4)]
    c[i]={(0,0,1)}
    for _ in range(11):
        c=tau_step(c)
    c[i]^=one
    M.append(c)
norm=set()
for p in permutations(range(4)):
    h=one
    for i in range(4):
        h=pmul(h,M[i][p[i]])
    norm^=h
check(norm=={(0,0,0),(3,2,1)},"norm mod p^7")

def times(x,y):
    z=(x if y&1 else 0) ^ ((x<<1) if y&2 else 0)
    return z^7 if z&4 else z
def psi(x):
    return sign(x^times(x,x))
sums=[]
for a in (1,2,3):
    den=num=0
    for x,y in product(range(4),repeat=2):
        sq=times(x,x)
        e=times(a,times(x,y)^times(sq,sq))
        den+=psi(e)
        num+=psi(e^times(a,y))
    check(den==4 and num==4*psi(a),"residue sums")
    sums.append([a,num,den])

# Unreduced differential for all units 1+P mod pi^12 with ord P>=5.
raw=[[0,0] for _ in range(3)]
for digs in product(range(4),repeat=7):
    p=[0]*5+list(digs)
    # P/(1+P) to order 15, in characteristic two.
    h=p+[0]*4
    for i in range(10,16):
        for j in range(5,min(i-4,12)):
            h[i]^=times(p[j],h[i-j])
    residue=0
    for power in (10,19):
        for j in (5,7,9,11):
            if power>=j:
                residue^=times(p[j],h[power-j+1])
    for a in (1,2,3):
        raw[a-1][0]+=psi(times(a,residue^p[6]))
        raw[a-1][1]+=psi(times(a,residue))
check(raw==[[1024*x,1024*y] for a,x,y in sums],"unreduced unit sums")

for m in (4,8,16,32,64):
    b=Q(1,m)
    for y in ([2*b,Q(1,3)] if m==4 else [2*b]):
        js=range(1,2*m+1)
        ii=range(1,4 if y==Q(1,3) else m+1)
        check(all((j-Q(1,2))*y>(j*b//1) for j in js),"strict character")
        forward=[i for i in ii if -(-i*y//1)-i*b<=b]
        reverse=[j for j in js if j>1 and (j-1)*y<=(j*b//1)]
        check((forward,reverse)==(([3],[4]) if y==Q(1,3) else ([],[])),"exception")

# Phases as exponents of exp(2 pi i/48). Unit determinant normalized at t.
rows=[]
for z in range(3,48,6):
    g=(7*z)%48
    W=(24+2*z)%48
    check(8*g%48==24 and (W+2*g)%48==24,"exceptional scalar")
    rows.append(["P",39,W,g,1])
for label,e in [("B*",0),("B0",0),("B1",16),("B2",32)]:
    for b in range(e//4,48,12):
        check(4*b%48==e,"torsion two")
        star=label=="B*"
        g=(24-3*b)%48 if star else e
        rows.append([label,38 if star else 40,(-b)%48,g,1 if star else -1])
check(len(rows)==len({tuple(row[1:4]) for row in rows})==24,"distinguishing labels")
print(json.dumps(dict(
   signed_basis=d,grade_one_words=256,central_sign=-1,standard_sign=-1,
   norm_monomials=sorted(norm),reduced_sums=sums,unreduced_sums=raw,
   conductor_counts=Counter(row[1] for row in rows),
   columns=["orbit","conductor_against_D4","standard_mod_48","D4_mod_48","rank3_correction"],
   lifts=rows),sort_keys=True,indent=2))
