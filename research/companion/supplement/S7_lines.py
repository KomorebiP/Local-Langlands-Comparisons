"""Unramified line probes at Swan seven. Phases are exponents modulo 8."""
from functools import lru_cache
from itertools import product
from S7_octic import labels, character
from S7_matrix import unit_values


class GF:
    def __init__(self, f):
        self.f, self.q = f, 1 << f
        poly = [0, 3, 7, 11, 19, 37, 67, 131, 285][f]
        def mul(a,b):
            z=0
            while b:
                if b&1: z ^= a
                b >>= 1
                a <<= 1
                if a >= self.q: a ^= poly
            return z
        self.m = [[mul(a,b) for b in range(self.q)] for a in range(self.q)]
        self.inv = [0]+[self.m[a].index(1) for a in range(1,self.q)]
        self.tr = []
        for a in range(self.q):
            b=0
            for _ in range(f): b = self.m[b][b]^a
            assert b<=1
            self.tr.append(b)

    def orbit(self,a):
        out=[a]
        while self.m[out[-1]][out[-1]]!=a:
            out.append(self.m[out[-1]][out[-1]])
        assert self.f%len(out)==0
        return out

    def poly(self,a):
        coeff=[1]
        for b in self.orbit(a):
            coeff=[c^self.m[b][d] for c,d in zip(coeff+[0],[0]+coeff)]
        assert max(coeff)==1
        return sum(c<<i for i,c in enumerate(coeff))

    def mult(self,A,B):
        n=len(A)
        C=[0]*n
        for i,a in enumerate(A):
            if a:
                for j in range(n-i): C[i+j] ^= self.m[a][B[j]]
        return C

    def norm(self,A):
        # Unramified norm into the binary truncated ring.
        Z=[1]+[0]*(len(A)-1)
        for _ in range(self.f):
            Z=self.mult(Z,A)
            A=[self.m[a][a] for a in A]
        assert max(Z)==1
        return sum(a<<i for i,a in enumerate(Z))

    def digit(self,A,g,h):
        # First principal coefficient of the ramified norm, after scaling out A[0].
        A=[self.m[a][self.inv[A[0]]] for a in A]
        out=0
        for i in range(1,len(A)):
            b=A[i]
            if b and i%2:
                for k in ([8,8-g]+([4] if h else [])):
                    if k%i==0:
                        w=1
                        for _ in range(k//i): w=self.m[w][b]
                        out ^= w
            if b:
                for j in range(i,len(A)): A[j] ^= self.m[b][A[j-i]]
        assert A==[1]+[0]*(len(A)-1)
        return out


@lru_cache(None)
def field(f): return GF(f)


def gamma(label,f,d):
    g,h,j,l,r=label
    k=field(f)
    n=9-g
    al=unit_values(character(g,j,l,r)[1:] + [0]*g)
    def ev(A):
        return (al[k.norm(A[:-1])] + 4*k.tr[k.m[d][k.digit(A,g,h)]])%8
    return ev


@lru_cache(None)
def tate(label,f,d,full=False):
    g,h,j,l,r=label
    k=field(f)
    n=9-g
    ev=gamma(label,f,d)
    # Trace of u^{-i}; the integral term 8/t drops out.
    tau=[0]
    for i in range(1,9):
        tau.append((int(i==g) ^ (tau[i-g] if i>g else 0)
                    ^ (tau[i-4] if h and i>4 else 0)))
    A=[0]*n
    for j0 in range(n-1,n//2-1,-1):
        def value(a):
            s=[1]+[0]*(n-1)
            s[j0]=a
            return ev(s)
        beta=[value(1<<i) for i in range(f)]
        b,=[v for v in range(k.q)
            if beta==[4*k.tr[k.m[v][1<<i]] for i in range(f)]]
        assert all(value(a)==4*k.tr[k.m[b][a]] for a in range(k.q))
        i=n-1-j0
        for a in range(i):
            if tau[8-j0-a]: b ^= A[a]
        A[i]=b
    assert A[0]==d
    shift=f*unit_values(character(g,j,l,r)[1:] + [0]*g)[(1^(1<<g)^(h<<4))% (1<<(8-g))]
    def phase(V):
        return (shift-ev(V)+4*sum(k.tr[v]*tau[8-i] for i,v in enumerate(V)))%8
    result=phase(A)
    if full:
        # All residue units and principal digits.
        counts=[0]*8
        for v in range(1,k.q):
            for tail in product(range(k.q), repeat=n-1):
                counts[(phase([v,*tail])-result)%8]+=1
        counts[0]-=k.q**(n//2)
        assert counts[:4]==counts[4:]
    return result


def probes(fmax=4):
    for f in range(1,fmax+1):
        k=field(f)
        for d in range(1,k.q):
            o=k.orbit(d)
            if len(o)==f and d==min(o):
                yield f,d,k.poly(k.inv[d])


def split(label):
    a,b,c,u,v=label
    assert u%2==c and v%4==2*a
    h1=(-u+4*(a+b+c+1))%8
    h3=(-v+4*a)%8
    return unit_values([h1,2*h1,h3,4*h1,4*b,2*h3,4])


def matrices():
    for a,b,c in product(range(2),repeat=3):
        for u,v in product(range(c,8,2),range(2*a,8,4)):
            yield a,b,c,u,v


def join():
    probes0=list(probes())
    chars={k:split(k) for k in matrices()}
    assert len({tuple(H[F] for _,_,F in probes0) for H in chars.values()})==64
    for key in labels():
        vals={F:tate(key,f,d) for f,d,F in probes0}
        match=[k for k,H in chars.items() if all(vals[F]==H[F] for F in vals)]
        assert len(match)==1,(key,vals,match)
        yield key,match[0],vals


if __name__=='__main__':
    print(list(probes()))
    for x,y,z in join(): print(x,y,z)
