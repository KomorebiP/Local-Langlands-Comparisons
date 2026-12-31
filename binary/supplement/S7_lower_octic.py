"""Cubic and half-level Tate sums. Phases are exponents modulo eight."""
from functools import lru_cache
from itertools import product
from S6r_octic import inv, root, norms, tensor, tate


def cases():
    for j,l,r in product(range(8), (1,3), (0,1)):
        yield 1,0,j,l,r
    for j,l in product((1,3,5,7), (0,2)):
        yield 3,0,j,l,0
    for h,j in product((0,1), (2,6)):
        yield 5,h,j,0,0


@lru_cache(None)
def tables(g,h):
    n = 3*(7-g)+1
    A = 1 ^ (h<<12) ^ (1<<(3*g))
    w = root(inv(A,32),3,32)<<8
    return norms(8,8-g,n),norms(w,3,n),inv(A,n)


def factors(g,h,j,l,r):
    chi = [v%8 for v in [0,j,2*j,2*l,4*j,4*r,4*l]][:8-g]
    standard = tate(chi,inv(1^(h<<4)^(1<<g),8-g),g-1)
    N_u,N_w,f = tables(g,h)
    assert N_w[0] == 1 and N_u[0] == 1
    alpha = tensor(N_u,chi)
    result=[]
    for v in (2,6):
        beta = tensor(N_w,[4,v,4])
        pair = tate([(a+b)%8 for a,b in zip(alpha,beta)],f,3*g-1)
        result.append((pair-3*standard)%8)
    return result


def middle():
    # All Gaussian integers here have integer real and imaginary parts
    # of magnitude at most four. The equality tests are exact.
    for size in (2,4):
        def mul(x,y):
            if size==2:
                return x*y
            return (x if y&1 else 0)^(((x<<1)^(7 if x&2 else 0)) if y&2 else 0)
        def trace(x):
            return x if size==2 else x^mul(x,x)
        for l,d in product((1,3),range(size)):
            def phase(e):
                return sum((1j)**(-l*trace(x))*
                           (-1)**(int(size==4 and x!=0)+trace(mul(d^e,x)))
                           for x in range(size))
            value=phase(0)
            assert value*value.conjugate()==size
            for e in range(1,size):
                assert phase(e)**2==(-1)**trace(mul(e,e))*value**2


def check():
    middle()
    count=0
    signatures={}
    for key in cases():
        g,h,j,l,r=key
        a,b,c=(1,r,j%2) if g==1 else (0,0,int(g==3))
        assert factors(*key)==[(4*b+a*v)%8 for v in (2,6)]
        I=(-j if g==1 else 2*l if g==3 else 0)%8
        signature=(a,b,c,I)
        signatures[signature]=signatures.get(signature,0)+1
        count+=1
    assert count==44 and len(signatures)==19
    assert sorted(signatures.values())==[2]*16+[4]*3
    print("44 octics; 88 cubic tests; 19 lower signatures with W^8; middle sums passed.")


if __name__=='__main__':
    check()
