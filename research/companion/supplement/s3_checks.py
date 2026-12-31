"""Binary rank eight, Swan three. Exact finite checks, standard library only."""
from fractions import Fraction as Q
from itertools import product
import json, csv, sys

def require(cond, msg):
    if not cond:
        raise ValueError(msg)

# Series over F4 using the basis 1,c; the same code restricts to F2.
def mul(a,b):
    z=(a if b&1 else 0)^((a<<1) if b&2 else 0)
    return z^7 if z&4 else z

def char(a,q):
    return (-1)**(a if q==2 else a^mul(a,a))

def prod(a,b,limit=24):
    c=0
    for i in range(limit):
        z=(a>>(2*i))&3
        if z:
            for j in range(limit-i):
                c ^= mul(z,(b>>(2*j))&3) << (2*(i+j))
    return c

def power(a,j,limit=24):
    p=1
    while j>0:
        if j&1:
            p=prod(p,a,limit)
        j>>=1
        if j:
            a=prod(a,a,limit)
    return p

def X(i):
    return 1<<(2*i)

def inv(a,lim):
    lead=a&3
    require(lead!=0,"unit pivot")
    p=mul(lead,lead)
    k=1
    while k<lim:
        p=prod(a,prod(p,p,lim),lim)
        k*=2
    require(prod(p,a,lim)==1,"inverse")
    return p

def multiplication(w,j):
    # w has order 8. Express multiplication by pi^j in O/(w^3).
    require((w&((1<<16)-1))==0 and (w>>16)&3,"base series")
    basis=[(power(w,h)<<(2*i)) for h in range(3) for i in range(8)]
    A=[]
    for i in range(8):
        row=[0]*8
        x=X(i+j)
        for k,p in enumerate(basis):
            leading=(x>>(2*k))&3
            if not leading:
                continue
            z=mul(leading,inv(p>>(2*k),1))
            row[k%8]^=z<<(2*(k//8))
            x^=prod(z,p)
        require(x==0,"change of basis")
        A.append(row)
    return A

def norm(A,z=1):
    # I+z A, determinant by unit pivot elimination over F4[w]/w^3.
    a=[[(i==j)^prod(z,v,3) for j,v in enumerate(row)] for i,row in enumerate(A)]
    ans=1
    for i in range(8):
        r=next(k for k in range(i,8) if a[k][i]&3)
        a[i],a[r]=a[r],a[i]
        ans=prod(ans,a[i][i],3)
        scale=inv(a[i][i],3)
        for k in range(i+1,8):
            b=prod(a[k][i],scale,3)
            for j in range(i,8):
                a[k][j]^=prod(b,a[i][j],3)
    return ans

def cubic_norms():
    rows=[]
    for delta in [0,1]:
        w=prod(X(8),inv(1^X(7)^(delta*X(8)),24))
        rows.append([norm(multiplication(w,j)) for j in range(5,14)])
    w=prod(X(8),power(1^X(3),5))
    require(prod(power(w>>16,3),1^X(3),16)==1,"inverse cube")
    rows.append([norm(multiplication(w,j)) for j in range(5,14)])
    index={power(1^X(1),i,3):i for i in range(4)}
    rows=[[index[x] for x in row] for row in rows]
    require(rows==[[0,0,0,0,2,0,0,0,0]]*2+[[3,0,0,0,0,2,0,0,2]],"two cubic norm tables")
    return rows

def quaternion():
    out=[]
    for q,d,delta in [(2,1,1),(4,1,0),(4,2,0),(4,3,0)]:
        # pi^2+v^3 pi=v^-2 ((1+dv^3)^(1/3)-1)+v^5+delta*v^6.
        # In precision 24, ord v=2, 1/3 = 3 mod 4, only powers 1,2,3 survive.
        v=0
        for _ in range(12):
            rhs=X(2)^prod(X(1),power(v,3))^prod(mul(d,d),power(v,4))^power(v,5)^prod(delta,power(v,6))^power(v,7)
            t=prod(mul(d,d),rhs)
            if t==v:
                break
            v=t
        require(v==prod(mul(d,d),rhs),"uniformizer")
        w=prod(power(v,4),inv(1^prod(v,X(1))^power(v,2)^power(v,3),24))
        trace=[]
        for j in range(6,14):
            A=multiplication(w,j)
            tr=0
            for k in range(8):
                tr^=A[k][k]
            require(tr&15==0,"trace")
            trace.append(tr>>4)
            for z in range(q):
                require(norm(A,z)==(1^prod(z,tr,3)),"linearized quaternion digit")
        require(trace[-1]==d,"last digit")
        num=den=0
        for x,y in product(range(q),repeat=2):
            c=mul(d,mul(x,y))
            den+=char(c,q)
            num+=char(c^mul(d,mul(x,x)^y),q)
        require(den==q and num==den*char(d,q),"quaternion sum")
        out.append(dict(q=q,d=d,delta=delta,trace=trace,numerator=num,denominator=den))
    return out

def cubic_sums():
    out=[]
    for e in (1,-1):
        sums=[[0,0],[0,0]]
        for a,b,c in product(range(8),range(4),range(2)):
            row=prod(prod(power(1^X(1),a,7),power(1^X(3),b,7),7),power(1^X(5),c,7),7)
            psi=(-1)**(1+((row>>6)&1)+((row>>12)&1))
            i=(e*(b-a))%4
            for k in range(2):
                sums[k][i%2]+=psi*(-1)**(i//2+k*(a+c))
        require(sums==[[-8,8*e],[-8,-8*e]],"cubic Gauss sum")
        out.append(sums)
    return out

def resultant_checks():
    # Eliminate X via the 3 by 3 multiplication matrix mod X^3-Y.
    for a,t,y in product(range(2),range(1,5),range(1,10)):
        c=[[0]*3 for _ in range(3)]
        for j in range(3):
            for k,f in ((8,1),(7,-t),(1,-a*t),(0,-t)):
                c[(k+j)%3][j]+=f*y**((k+j)//3)
        p,q,r=c
        det=p[0]*(q[1]*r[2]-q[2]*r[1])-p[1]*(q[0]*r[2]-q[2]*r[0])+p[2]*(q[0]*r[1]-q[1]*r[0])
        require(det==y**8-3*t*t*y**3*(a+y*y)-t**3*(1+y*(a+y*y)**3),"companion polynomial")
    return 72

def bounds():
    def cut(b,y,n,r,exceptions=([],[],[])):
        first=[j for j in range(1,n+1) if (j-Q(1,2))*y<=j*b//1]
        second=[j for j in range(2,n+1) if (j-1)*y<=j*b//1]
        third=[i for i in range(1,r+1) if -(-i*y//1)-i*b<=b]
        require((first,second,third)==exceptions,"shift exceptions")
    cut(Q(3,8),Q(1,2),8,4,([],[3],[2]))
    cut(Q(3,8),Q(2,3),8,4)
    for s in range(4,13):
        n=2**s
        cut(Q(3,n),Q(4,n),n,n//2)
        cut(Q(2,n),Q(3,n),n//2,n)
        require(3*(n//4+1)<n,"projective threshold")
    return [2**s for s in range(4,13)]

def lifts():
    # exponents mod 32 for primitive 32nd root, -1 at exponent 16
    rows=[]
    for name,u,g,raw in [('H',0,16,0),('Q',16,0,0),('M+',8,8,20),('M-',24,24,12)]:
        a=int(u%16!=0)
        require((16-u)%32==g,"cubic ratio")
        for z in range(32):
            if (8*z-a*u)%32:
                continue
            root=(raw+3*z)%32
            choices=[k for k in range(32) if (8*k-a*u)%32==0 and (16*a+3*k-root)%32==0]
            require(len(choices)==1,"orientation")
            require((8*root-3*a*u)%32==0,"standard eighth power")
            require(2*g%32==a*16,"deep correction")
            rows.append([name,u,z,choices[0],root,g,(3*root+g)%32,(4*root)%32,(-1)**a])
    require(len(rows)==len({(r[4],r[6]) for r in rows})==32,"distinct test vectors")
    return rows

if __name__=="__main__":
    columns=["class","matrix_u","Weil_shift","matrix_prime","standard","cubic_ratio","pair_D3","pair_D4","D2_Bi_correction_sign"]
    result=dict(resultant_points=resultant_checks(),norm_tables=cubic_norms(),
                cubic_sums=cubic_sums(),quaternion=quaternion(),higher_ranks=bounds(),
                columns=columns,lifts=lifts())
    if sys.argv[1:]==["--csv"]:
        out=csv.writer(sys.stdout,lineterminator="\n")
        out.writerow(columns)
        out.writerows(result["lifts"])
    else:
        print(json.dumps(result,indent=2,sort_keys=True))
