"""Direct comparison with the split formulas. Exponents modulo 48.
No CSV is opened. Arithmetic inputs are matrix sums on GL(2)."""
from itertools import product
from quadratic import rows

def index_five():
    for j,c in product(range(8),range(2)):
        b,I = j%2,6*j
        U = 2*I + 24*b*(1+c)
        def cubic(v):
            return 2*I + (b-1)*v + 24*(1+(1-b)*c)
        def mono(p):
            return -p//4 - p*((1+b+c)%2) + (1-2*b)*I + 24*b*c
        yield (5,b,c,j),tuple(x%48 for x in (
            I,U,24*(1-b),cubic(12),cubic(-12),
            23,(b+2*c)*I,23,24*c,23,mono(12),23,mono(-12)))

def other():
    labels=[(0,0),(24,0),(-12,-3),(12,3)]
    for r,a,b in ((1,0,0),(1,1,0),*( (3,a,b) for a,b in product(range(2),repeat=2) )):
        I=24*(a if r==1 else (1+a+a*b)%2)
        sq=(24*a*(1-b)-b*I)%48
        for e in (0,1):
            i=2*a+(e if r==1 else 0)
            s,z=labels[i]
            L=0 if r==1 else sq//2+24*e
            data=[I,24*(a+b),0,24*(1+b),24*(1+b)]
            for h,(m,y) in enumerate(labels):
                if h//2!=a:
                    data.extend((22,24+m-s+2*y-L+(m*(1-b) if r==3 else 0)))
                elif r==1:
                    data.extend((19,2*y) if i==h else (20,24+4*y))
                elif h==i:
                    data.extend((21,6*y-b*L))
                else:
                    data.extend((21,3*(y-z)+(2*b-1)*L+(1-b)*s))
            yield (r,a,b,e),tuple(x%48 for x in data)

if __name__=="__main__":
    if not __debug__: raise RuntimeError("Run with assertions enabled")
    arithmetic=dict(rows())
    split=dict([*index_five(),*other()])
    assert len(arithmetic)==len(split)==len(set(arithmetic.values()))==28
    assert sorted(arithmetic.values())==sorted(split.values())
    print("28 distinct joint signatures, 112 contact entries. Independent of archived tables.")
