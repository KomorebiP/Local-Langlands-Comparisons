"""Finite candidate field equations for the two tower constructions.
Lists may contain isomorphic fields and non-inducing subspaces. No claim
that each listed field is selected by any particular representation."""
from pathlib import Path
from itertools import product
import io,csv,sys
from verify_tower import check,mod

def field(f):
    # Find a primitive element by testing its full nonzero orbit.
    N=1<<f
    for p in range(N+1,2*N,2):
        t=1
        logs=[-1]*N
        powers=[]
        while logs[t]<0:
            logs[t]=len(powers)
            powers.append(t)
            t=mod(t*2,p)
        if len(powers)==N-1:break
    check(len(powers)==N-1 and t==1 and logs[0]==-1)
    def mul(a,b):
        return 0 if a*b==0 else powers[(logs[a]+logs[b])%(N-1)]
    def phi(a,k=1):
        return 0 if not a else powers[((1<<(k%f))*logs[a])%(N-1)]
    def div(a,b):
        check(b!=0)
        return 0 if not a else powers[(logs[a]-logs[b])%(N-1)]
    return p,mul,phi,div

def reduce_basis(a,basis):
    for b in basis:
        a=min(a,a^b)
    return a

def add(basis,a):
    a=reduce_basis(a,basis)
    check(a!=0)
    return tuple(sorted([min(b,b^a) for b in basis]+[a],reverse=True))

def gen(d):
    s=[0]
    for a in d:s=s+[b^a for b in s]
    return sorted(s)

def weak():
    out=io.StringIO()
    w=csv.writer(out,lineterminator='\n')
    w.writerow(['k','h','n','f','modulus','digit1','digit2','digit3','A','B','C','flag1','flag2','flag3'])
    for k,h,n,f in [(0,0,15,15),(1,0,9,9),(1,1,3,12)]:
        p,mul,phi,div=field(f)
        def at(x):
            return x^phi(x,6)^phi(x,3)^((1-k)*(phi(x,2)^phi(x,4)))^(h*(phi(x)^phi(x,5)))
        digits=[x for x in range(1<<f) if not at(x)]
        check(len(digits)==64 and all(phi(x,4*n)==x for x in digits))
        spaces={()}
        for _ in range(3):
            spaces={add(s,x) for s in spaces for x in digits if reduce_basis(x,s)}
        check(len(spaces)==1395)
        n0=0
        for s in sorted(spaces):
            if any(reduce_basis(phi(x,n),s) for x in s):continue
            # Canonical invariant flag in the digit space by successive fixed cosets.
            flag=()
            D=gen(s)
            chain=[]
            for _ in range(3):
                x=next(x for x in D if reduce_basis(x,flag) and not reduce_basis(x^phi(x,n),flag))
                flag=add(flag,x)
                chain.append(x)
            check(flag==s)
            poly=[1]
            for x in D:
                poly=[mul(a,x)^b for a,b in zip(poly+[0],[0]+poly)]
            check(poly[1]!=0 and poly[8]==1 and all(not poly[i] for i in [0,3,5,6,7]))
            A,B,C=[phi(div(poly[i],poly[1]),-j) for i,j in [(2,1),(4,2),(8,3)]]
            check(all(phi(x,n)==x for x in (A,B,C)))
            for d in D:
                # h_d(Z)^2 + h_d(Z) = d Q(Z).
                l1=mul(C,d)
                l2=mul(B,d)^phi(l1)
                l4=mul(A,d)^phi(l2)
                check(phi(l4)==d)
            w.writerow([k,h,n,f,p,*s,A,B,C,*chain])
            n0+=1
        print('weak', k,h,'field degree',f,'modulus',p,'stable subspaces',n0)
    return out.getvalue().encode()

def quartic():
    out=io.StringIO()
    w=csv.writer(out,lineterminator='\n')
    w.writerow(['j','c0','c1','c3','c5','c7','c9','line_break','line_count'])
    total=count=0
    for j in (3,7,9):
        for low in product((0,1),repeat=(j+1)//2):
            cs=low+(1,)+(0,)*((9-j)//2)
            w.writerow([j,*cs,21-j,1<<(20-j)])
            count+=1
            total+=1<<(20-j)
    check(count==52)
    print('quartic last fields',count,'line candidates with multiplicity',total)
    return out.getvalue().encode()

if __name__=='__main__':
    for f,v in [('quartic_fields.csv',quartic()),('weak_fields.csv',weak())]:
        path=Path(__file__).with_name(f)
        if '--write' in sys.argv:path.write_bytes(v)
        else:check(v==path.read_bytes())
    print('PASS explicit equation lists, stable flags and additive polynomial checks.')
