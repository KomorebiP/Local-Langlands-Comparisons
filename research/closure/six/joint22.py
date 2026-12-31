"""Split first-unit calculations in Contact22, compared without a CSV.
Use exponents modulo 24 except for the final quartic coordinate (modulo 48).
"""
from itertools import product
from induced import F, mul, tr, norms, sign
from drop import records

def split():
    for a,i,j,tau in product(F,(0,1),(0,1),(0,8,16)):
        x,y=sign(a)//2+12*i, sign(mul(a,2,2))//2+12*j
        L=(0,x,y,(x+y+sign(mul(a,2)))%24)
        if (a,L,tau)>=(mul(a,a),tuple(L[mul(z,z)] for z in F),-tau%24):continue
        for h,z in product(F,repeat=2):
            assert (L[h]+L[z]-L[h^z]-sign(mul(a,h,z)))%24==0
        values=[-L[a]%24,(-L[1]+sign(a))%24,sign(a)]
        for v in (6,18):
            values.append((-L[1]+12*(1+norms(a))-v*tr(a))%24)
        for b,s,wy in ((0,0,0),(0,12,0),(1,6,-3),(1,18,3)):
            m=-s%24
            A=a^b
            if a==b:
                d,=[d for d in F if all(
                    (L[z]-m*tr(z)-12*b*norms(z)-sign(mul(d,z)))%24==0 for z in F)]
                k=2 if d else 0
                p=-(d-1)*tau if d else 12
            elif a in (0,1):
                k=4
                if L[2]==L[3]:
                    s0=L[2]-12*a
                    p=-(s0+m+12*a)
                else:p=12
            else:
                k=4
                if b==0:p=12 if (m+L[a])%24==0 else 12+L[1]
                else:p=L[1] if (L[1]-s-L[a])%24==0 else 12
                p-=tau*(A-1)
            values.extend((18+k,(2*p+(6-k)*wy)%48))
        yield tuple(values)

if __name__=="__main__":
    if not __debug__: raise RuntimeError("Run with assertions enabled")
    a=list(split())
    assert len(a)==len(set(a))==22
    assert sorted(a)==sorted(records())
    print("22 distinct joint signatures, 88 contact entries. Independent of archived tables.")
