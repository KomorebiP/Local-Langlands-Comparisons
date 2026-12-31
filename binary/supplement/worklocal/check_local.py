"""Enumerate remaining local proof obligations, never their unknown values."""
import csv, io, sys
from itertools import product
from collections import Counter
from pathlib import Path
here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'worknine'))
from check_nine import g, coord, times, inv, bit

def require(p):
    if not p:
        raise ArithmeticError('enumeration failed')

def cubic():
    # pi^3 = 2. Integers x encode a0+a1*pi+a2*pi^2 as bits
    # at positions 3i+j for bit i of coefficient j.
    def digits(x):
        return [sum(((x>>(3*i+j))&1)<<i for i in range(3)) for j in range(3)]
    def mul(x,y):
        t = [0]*3
        for i,a in enumerate(digits(x)):
            for j,b in enumerate(digits(y)):
                t[(i+j)%3] += a*b*(2**((i+j)//3))
        return sum(((a>>i)&1)<<(3*i+j) for j,a in enumerate(t) for i in range(3))%128
    units={}
    for v in product(range(8),range(2),range(2),range(2)):
        x=1
        for c,j,order in zip(v,[1,3,5,6],[8,2,2,2]):
            y=1
            for i in range(order):
                if i<c:
                    x=mul(x,1+(1<<j))
                y=mul(y,1+(1<<j))
            require(y==1)
        require(x not in units)
        units[x]=v
    require(set(units)==set(range(1,128,2)))
    def add(v,w):
        return tuple((a+b)%n for a,b,n in zip(v,w,(8,2,2,2)))
    for x,y in product(units, repeat=2):
        require(units[mul(x,y)]==add(units[x],units[y]))
    def val(k,x):
        return sum(c*a*t for c,a,t in zip(k,units[x],(1,4,4,4)))%8
    br={k:max([0]+[j for j in range(1,7) if val(k,1+(1<<j))])
        for k in units.values()}
    require(Counter(br.values())=={0:1,1:1,2:2,3:4,4:8,5:16,6:32})
    # For the binary weak character the norm of 1+pi is 3.
    digit = (4,1,0,0)
    require(br[digit]==3)
    for m,s in [(4,1),(5,3),(6,4)]:
        require(3*s<=2*m and 54+8*s<16*m)
        shifts={add(k,d) for k in br if br[k]<=s for d in [(0,0,0,0),digit]}
        orbits={frozenset(add(k,v) for v in shifts) for k in br if br[k]==m}
        require(len(orbits)==2)
        require(all(len(o)==len(shifts) for o in orbits))
        require(all(len({k[0]%(4 if m==4 else 2) if m<6 else k[2] for k in o})==1 for o in orbits))
        print("Cubic break",m,"classes before permutation step",len(orbits),
              "sizes",list(map(len,orbits)))
    # A binary line at break two pulls back via Norm to a character
    # trivial on 1+pi^5. The extra character at break five has value -1 there.
    require((1+2**5)%8==1)
    for e in (3,5):
        for w in (6,7,9):
            jumps=[j for j in range(1,2*e,2) if j%e and 5*j<=e*w<=7*j]
            require(jumps=={(3,9):[5],(5,7):[7],(5,9):[7,9]}.get((e,w),[]))
            require(all(9*e<8*j and 2*j<=e*w-3*j for j in jumps))
    print('PASS cubic group law, twist orbits and quartic single-jump ranges.')

def columns():
    # Leading digit orbit representatives in degrees 1..4 labeled by the
    # minimal polynomial of S as a binary mask. Weak probes use inverse roots.
    def divide(x,y):
        while x.bit_length()>=y.bit_length():
            x ^= y<<(x.bit_length()-y.bit_length())
        return x
    polys=[x for x in range(3,32,2) if all(divide(x,y) for y in range(3,x,2))]
    require(polys==[3,7,11,13,19,25,31])
    return [('line',f.bit_length()-1,2,f) for f in polys]+[
        ('cubic',3,4,1),('cubic',3,4,3),('cubic',3,5,0),('cubic',3,5,1)]

def enumerate_cases():
    odds=range(1,16,2)
    def tau(p):
        z=0
        for i in range(9,-1,-1):
            z=times(z,times(2,inv(3)))^bit(p,i)
        return z
    def power(v,b):
        return tuple(x*b%16 for x in v)
    def change(c,b):
        return (*c[:3],(b*c[3])%4) if c[0]=='cubic' and c[2]==4 else c
    masks=[g(j) for j in (1,3,5,7,9)]
    twin={tuple(H[i] for i in masks):tuple(H[tau(i)] for i in masks) for H in coord(9)}
    require(len(twin)==256 and sum(k==v for k,v in twin.items())==16)
    cols=columns()
    done=set()
    rows=[]
    for v,c in product(sorted(twin),cols):
        if (v,c) in done:
            continue
        orbit={(power(w,b),change(c,b)) for w in [v,twin[v]] for b in odds}
        require(not orbit.intersection(done))
        done.update(orbit)
        rows.append((*v, int(v==twin[v]),*c,len(orbit)))
    require(done==set(product(twin,cols)))
    print("Rows",len({v[:5] for v in rows}),"paired obligations",len(rows),
          "without fixed rows",sum(1-r[5] for r in rows))
    print("Per test kind",Counter((r[6],r[8]) for r in rows))
    out=io.StringIO()
    w=csv.writer(out,lineterminator='\n')
    w.writerow(['H1','H3','H5','H7','H9','fixed','kind','degree','break_upstairs','label','orbit_size'])
    w.writerows(rows)
    return out.getvalue().encode()

if __name__=='__main__':
    cubic()
    data=enumerate_cases()
    p=here/'local_cases.csv'
    if '--write' in sys.argv:
        p.write_bytes(data)
    else:
        require(p.read_bytes()==data)
        print("PASS exact case manifest.")
