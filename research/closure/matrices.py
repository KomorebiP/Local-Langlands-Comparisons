"""Integer checks of the real inducing representation, with sqrt(8) T integral."""
from itertools import product

basis=[v for v in range(16) if v.bit_count()&1]
def S(v):
    return ((v<<1)&15)+(v>>3)
def bit(v,i):
    return v>>(i%4)&1
def s(t):
    return 1-2*(t&1)
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
def transpose(M):
    return list(zip(*M))
def mat(f):
    return [[f(v,w) for w in basis] for v in basis]
def multiply(x,y):
    return [[dot(a,b) for b in transpose(y)] for a in x]
def scale(x,c):
    return [[c*v for v in row] for row in x]
def A(x):
    a,b=x&15,x>>4
    return mat(lambda v,w: int(w==v^b^S(b))*s((a&S(b)).bit_count()+(a&v).bit_count()+b))
def main():
    if not __debug__: raise RuntimeError("Assertions must be enabled")
    I=mat(lambda v,w:int(v==w))
    B=mat(lambda v,w:s(w)*int(v==S(w)))
    indicators=[A(1<<k) for k in (0,4,1,5,2,6,3,7)]
    # Solve the column recurrences starting with f_0.
    signs={1:[1]*8}
    for _ in range(4):
        for w,col in list(signs.items()):
            for j in range(4):
                nxt=w^(1<<j)^(1<<((j+1)%4))
                vcol=[y*s((j==0)+bit(v,j+1)) for v,y in zip(basis,col)]
                assert signs.setdefault(nxt,vcol)==vcol
    T=mat(lambda v,w:signs[w][basis.index(v)])
    assert multiply(T,transpose(T))==scale(I,8)
    assert multiply(T,T)==scale(B,-8)
    assert multiply(multiply(B,B),multiply(B,B))==scale(I,-1)
    for i,g in enumerate(indicators):
        assert multiply(T,g)==multiply(indicators[(i+1)%8],T)
    for parity in (0,1):
        Z=I
        for g in indicators[parity::2]: Z=multiply(Z,g)
        assert Z==scale(I,-1)
    mats=[A(x) for x in range(256)]
    for x,i in product(range(256),range(8)):
        y=1<<((i//2)+4*(i%2))
        j=(i+1)%8
        factor=s(x>>((j//2)+4*(j%2)))
        assert multiply(mats[x],mats[y])==scale(mats[x^y],factor)
    total=[[sum(C[i][j] for C in mats) for i in range(8)] for j in range(8)]
    assert multiply(total,B)==scale(I,16)
    assert multiply(total,multiply(T,T))==scale(I,-128)
    print("256 cosets, 2048 generator products, two parity signs, T^8 and GJ phase verified.")
if __name__=="__main__": main()
