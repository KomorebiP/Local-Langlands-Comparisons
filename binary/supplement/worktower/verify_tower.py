"""Reproduce the division of the last 114 rows and the lower phases.
This computes finite inputs and predictions, not a second set of octic sums."""
from pathlib import Path
from collections import Counter
from itertools import product
import csv, io, sys
root=Path(__file__).resolve().parent
sys.path[:0]=[str(root.parent/k) for k in ('worklocal','worknine')]
from check_nine import times
from check_local import columns
from lower_values import expected

def check(p):
    if not p:raise ArithmeticError("tower verification failed")

def binary_product(x,y):
    return sum_poly(x<<j for j in range(y.bit_length()) if (y>>j)&1)

def sum_poly(L):
    s=0
    for t in L:s^=t
    return s

def mod(x,f):
    while x.bit_length()>=f.bit_length():x^=f<<(x.bit_length()-f.bit_length())
    return x

def equal_cubic(m,j):
    # Enumerate the actual principal units in F2[pi] / pi^(m+1).
    j0=j+(2 if m==4 else 1)
    w={}
    for a,b,c in product(range(8),range(2),range(2)):
        u=1
        for i,n in ((1,a),(3,b),(5,c)):
            for _ in range(n):u=times(u,1+(1<<i),6)
        w[u]=2*j0*a+8*(m==5)*c
    check(len(w)==32)
    def vec(d):
        out=[0]*8
        for t in range(1,1<<(m+1),2):
            a,b,c=[(t>>i)&1 for i in (1,2,3)]
            # Norm of 1+a*pi+b*pi^2+c*pi^3 modulo t_ground^2
            k=(-w[t]+8*d*(a+a*b+c)+8*(t>>m))%16
            out[k%8]+=(-1)**(k//8)
        return out
    a,b=vec(0),vec(1)
    check(any(a))
    for s in range(16):
        if a==b:return s
        a=[-a[-1]]+a[:-1]
    raise ArithmeticError("not a phase")

def lower():
    check(binary_product(7,31)==93 and binary_product(7,binary_product(7,7))==107)
    for k,h,n in ((0,0,15),(1,0,9),(1,1,3)):
        p=73+20*(1-k)+34*h
        check(mod(1<<(4*n),p)==1)
    for c in columns():
        if c[0]=='cubic':
            i=equal_cubic(*c[-2:])
            check(expected(3,*c)==(i+8*(c[-2]==5 and c[-1]==0))%16)
            check(2*i%16==expected(5,*c) and 4*i%16==expected(17,*c))
        check(expected(21,*c)==(expected(5,*c)+expected(17,*c))%16)
    for m,twicex,a,L in ((7,7,4,4),(13,21,5,12),(17,21,12,12),
                         (9,4,7,3),(11,12,5,7),(19,12,13,7)):
        check(twicex<2*L<=2*m and m-L+1<=a)
        if a>m-L+1:check(3*(a-1)<=2*m and twicex+a-1<2*m)
    print('PASS translation polynomials, transfer ranges, cubic line sums and digit products.')

def manifest():
    original=list(csv.DictReader((root.parent/'worklocal/remaining.csv').read_text().splitlines()))
    out=io.StringIO()
    w=csv.writer(out,lineterminator='\n')
    w.writerow(list(original[0])+['A','branch','tame_index','residue_degree','swan9_target','tower_target','proof'])
    counts=Counter()
    pairs=Counter()
    rows=set()
    data=[]
    for r in original:
        u,v,b,d,t=map(int,list(r.values())[:5])
        check(t==8 and d in [0,8] and u%2==0 and v%8==0 and b in [0,8])
        mask=1+4*(d//8)+16*(b//8)
        c=(r['kind'],int(r['degree']),int(r['break_upstairs']),int(r['label']))
        check(c in columns() and r['fixed']=='0')
        if d:
            branch,e,n='quartic',3,3
        else:
            check(u in (4,12) and 4*u%16==0 and 2*u%16==8)
            branch,e,n='weak',1,{(0,0):15,(8,0):9,(8,8):3}[v,b]
        power=e*n
        wgt=int(r['orbit_size'])
        y=expected(mask,*c)
        total=(power*y)%16
        w.writerow(list(r.values())+[mask,branch,e,n,y,total,'Theorem on the product identities'])
        data.append((u,v,b,d,columns().index(c),wgt,power,y,total))
        counts[branch]+=1
        pairs[branch]+=wgt
        rows.add((u,v,b,d))
    check(counts=={'quartic':84,'weak':30} and len(rows)==11 and pairs=={'quartic':352,'weak':66})
    print('PASS',counts,pairs,'11 representative rows. Values are targets of the two proofs.')
    return out.getvalue().encode(),data

def formal(data):
    source=(root/'Table.in').read_text(encoding='utf8')
    return source.replace('%DATA%',',\n'.join('  ⟨'+', '.join(map(str,t))+'⟩' for t in data)).encode()

if __name__=='__main__':
    lower()
    table,entries=manifest()
    for f,x in [('tower.csv',table),('Table.lean',formal(entries))]:
        p=root/f
        if '--write' in sys.argv:p.write_bytes(x)
        else:check(p.read_bytes()==x)
    print('PASS tower manifest and Lean data.')
