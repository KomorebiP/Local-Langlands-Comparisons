"""Reproduce finite checks for the binary Q_2 extension. Python 3.12, no packages."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
import S7q_twists
import S7q_cubic as cubic
import S7_lines
import S7_octic


def count(rank,swan,q):
    # Ranks are powers of two. T is count at self-twist order one.
    def T(n,w,q):
        if not w:return (q-1)*int(n==1)
        value=q**(w-1)
        if n%2==w%2==0:value-=q**(w//2-1)
        return (q-1)**2*value
    out=Counter()
    for t in (1,2,4,8):
        if rank%t or swan%t:continue
        n,w=rank//t,swan//t
        val=T(n,w,q**t)
        if t>1:val-=T(n,w,q**(t//2))
        assert val>=0 and val%t==0
        if val:out[t]=val//t
    return out


def totals(C):
    return sum(C.values()),sum((8//t)*C[t] for t in C)


def inventory():
    old=[count(8,w,2) for w in range(8)]
    assert [totals(C) for C in old]==[(30,30),(1,8),(5,24),(4,32),(73,208),
                                      (16,128),(98,504),(64,512)]
    assert totals(sum(old,Counter()))==(291,1446)
    allrows=Counter()
    for f,target in zip((1,2,4,8),[(291,1446),(348,996),(1035,1710),(7650,7650)]):
        K=S7_lines.field(f)
        orbits={min(K.orbit(x)) for x in range(1,K.q) if len(K.orbit(x))==f}
        n=8//f
        C=sum((count(n,w,2**f) for w in range(n)),Counter())
        packet=Counter({t*f:v*len(orbits) for t,v in C.items()})
        assert totals(packet)==target
        allrows+=packet
    assert allrows==count(8,8,2)=={1:120,2:267,4:837,8:8100}
    assert totals(allrows)==(9324,11802)
    print('Swan 0-7: 291 families, 1446 lifts. Swan 8: 9324 families, 11802 lifts by two counts.')


def bounds():
    levels={m:[Q(w,m) for w in range(m+1,2*m)] for m in range(1,8)}
    assert {y for m in range(1,5) for y in levels[m]}=={Q(5,4),Q(4,3),Q(3,2),Q(5,3),Q(7,4)}
    # Conditional inequalities in S7q-upper, not classification of the images.
    exceptions=set()
    for y in levels[6]:
        for j in range(3,6,2):
            if j>=3*y:continue
            if 6*y-j<6:exceptions.add((int(6*y),j))
    assert exceptions=={(7,3),(8,3)}
    for y in levels[4]:
        jumps=[j for j in range(1,6,2) if j<3*y and j%3]
        if len(jumps)>1:
            assert (jumps,y)==([1,5],Q(7,4))
            for n in (8,10,12,14):
                s=Q(n-1,n)
                assert 4*3*y-3*5==6 and 2*3*s<6
                assert 1+2*(5-1)+4*(3*y-5)==10 and 2*(1+2*(3*s-1))<10
    print('Ranks up to seven: checked the quadratic exceptions and the quartic two-jump bounds.')


def cubics():
    tests=list(cubic.kchars())
    amounts=Counter()
    for label in S7_octic.labels():
        for b,params,xi in tests:
            quotient=cubic.evaluate(label,b,xi)
            expected=3*S7_lines.tate(label,1,1)%8 if b==3 else 0
            assert quotient==expected,(label,b,params,expected,quotient)
            amounts[b]+=1
    assert amounts=={3:176,4:352,5:704}
    print('Q_2 octic by cubic Tate sums: 176 level-one, 352 at 4/3, 704 at 5/3.')


if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions required')
    S7q_twists.check()
    cubics()
    bounds()
    inventory()
