"""Direct finite unit sums for S7q-twists. No high subgroup averaging used."""
from collections import Counter
from functools import lru_cache
from itertools import product

# (v_K(2) = a, relative degree, g, ground break).
# t^a=2. u^e=t(1+u^g), or u^e=t for g=0.
# Compare with the equal-characteristic binary series fields.
CASES = ((1,1,0,1),(1,1,0,2),(1,3,0,1),(1,3,0,2),(1,3,0,3),
         (1,4,1,1),(1,4,1,2),(1,4,3,2),
         (1,8,1,1),(1,8,3,1),(1,8,5,1),
         (2,2,1,2),(2,2,1,3),(2,3,0,2),(2,3,0,3),
         (2,4,1,2),(2,4,1,3),(2,4,3,3),
         (3,2,1,3),(3,2,1,4),(3,3,0,3))
ORDER=64


def binary(P,a,N,mixed):
    # Evaluate in the binary digits of the t-adic ring modulo t^N.
    p=(list(P)+[0]*N)[:N]
    z=0
    for i,x in enumerate(p):
        z|=(x%2)<<i
        if mixed and i+a<N: p[i+a]+=x//2
    return z


def line_characters(a,m,mixed):
    # All characters on U^1/U^(m+1) nontrivial on the last bit.
    def mult(x,y):
        return binary([sum(((x>>j)&1)*((y>>(i-j))&1) for j in range(i+1))
                       for i in range(m+1)],a,m+1,mixed)
    chars=[{1:0,1+(1<<m):ORDER//2}]
    for i in range(m-1,0,-1):
        z=1+(1<<i)
        nxt=[]
        for C in chars:
            val=C[mult(z,z)]
            assert val%2==0
            for s in (val//2,val//2+ORDER//2):
                B=C.copy()
                for x in C:B[mult(z,x)]=(C[x]+s)%ORDER
                nxt.append(B)
        chars=nxt
    assert len(chars)==1<<(m-1)
    for C in chars:
        assert len(C)==1<<m
        for x,y in product(C,repeat=2):
            assert C[mult(x,y)]==(C[x]+C[y])%ORDER
    return chars


def add(A,B,sign=1):
    return tuple(a+sign*b for a,b in zip(A,B))


def mul(A,B):
    return tuple(sum(A[j]*B[i-j] for j in range(i+1)) for i in range(len(A)))


@lru_cache(None)
def summands(e,g,m):
    # Integral multiplication matrices, truncated only in the indeterminate t.
    c=e*m-g
    zero=(0,)*(m+1)
    one=(1,)+(0,)*m
    def shift(A):return (0,)+A[:-1]
    powers=[(one,)+(zero,)*(e-1)]
    for i in range(1,c+e):
        W=powers[-1]
        out=[shift(W[-1]),*W[:-1]]
        if g:out[g]=add(out[g],shift(W[-1]))
        powers.append(tuple(out))
    def det(M):
        terms={0:one}
        for row in M:
            nxt={}
            for mask,x in terms.items():
                for i,y in enumerate(row):
                    if mask>>i&1 or not any(y):continue
                    key=mask|(1<<i)
                    parity=(mask>>i).bit_count()%2
                    nxt[key]=add(nxt.get(key,zero),mul(x,y),1-2*parity)
            terms=nxt
        return terms[(1<<e)-1]
    result=[]
    for V in range(1,1<<(c+1),2):
        M=[[zero for i in range(e)] for j in range(e)]
        for bit in range(c+1):
            if (V>>bit)&1:
                for j in range(e):
                    M[j]=[add(a,b) for a,b in zip(M[j],powers[j+bit])]
        trace=tuple(sum(M[j][j][i] for j in range(e)) for i in range(m+1))
        norm=det(M)
        assert norm[0]==1 and trace[0]==e
        result.append((V,trace,norm))
    return result


def gauss(a,e,g,m,chi,mixed):
    # Accumulate by residue mod u^b, so all lambda of break < b are checked.
    b=e*a-g
    buckets={}
    total=Counter()
    for V,tr,norm in summands(e,g,m):
        psi=0
        for i,r in enumerate(tr):
            if i==m or (mixed and (m-i)%a==0):
                d=1<<((m-i)//a+1)
                assert ORDER%d==0
                psi+=r*(ORDER//d)
        phase=(psi-chi[binary(norm,a,m+1,mixed)])%ORDER
        buckets.setdefault(V% (1<<b),Counter())[phase]+=1
        total[phase]+=1
    return buckets,total


def convolution(x,y,adjoint=False):
    out=[0]*(ORDER//2)
    for i,a in x.items():
        for j,b in y.items():
            k=(i-j if adjoint else i+j)%ORDER
            out[k%(ORDER//2)]+=a*b*(1-2*(k//(ORDER//2)))
    return out


def check():
    combos=probes=disagreements=0
    for a,e,g,m in CASES:
        b=e*a-g
        c=e*m-g
        assert 1<=b<=c<=11
        def charts(mixed):
            return [(C,gauss(a,e,g,m,C,mixed)) for C in line_characters(a,m,mixed)]
        for (C,(X,xx)),(D,(Y,yy)) in product(charts(True),charts(False)):
            if any(C[z]!=D[z] for z in range(1,1<<(m+1),1<<(m-a+1))):continue
            # Mixed and equal unit sums have the correct absolute square.
            for Z in (xx,yy):
                assert convolution(Z,Z,True)==[1<<(c+1)]+[0]*(ORDER//2-1)
            assert set(X)==set(Y) and len(X)==1<<(b-1)
            for v in X:
                assert convolution(X[v],yy)==convolution(Y[v],xx),(a,e,g,m,v)
            if any(xx[i]-xx[i+ORDER//2]!=yy[i]-yy[i+ORDER//2] for i in range(ORDER//2)):
                disagreements+=1
            combos+=1
            probes+=len(X)
    assert disagreements>0
    print('Twist transfer: %d extensions with break choices, %d matched pairs of twists, '
          '%d ratios by finite Fourier inversion.'%(len(CASES),combos,probes))
    print('%d pairs had different raw denominator sums before cancellation.'%disagreements)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions required')
    check()
