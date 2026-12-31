"""Finite Laurent expansions in S6p-tower, with coefficients in F4."""
from itertools import product
from s6_checks import mul, sq, trace

def add(*rows):
    out={}
    for row in rows:
        for n,x in row.items():
            out[n]=out.get(n,0)^x
    return {n:x for n,x in out.items() if x}

def times(*rows):
    out={0:1}
    for row in rows:
        joined={}
        for j,x in out.items():
            for i,y in row.items():
                joined[i+j]=joined.get(i+j,0)^mul(x,y)
        out=add(joined)
    return out

def reduce_poles(row):
    out={}
    for n,x in row.items():
        if n>=0:continue
        while n%2==0:
            x=sq(x)
            n//=2
        out[n]=out.get(n,0)^x
    return add(out)

def run():
    count=0
    for r,e in product(range(1,4),range(4)):
        p=mul(r,e)
        h=add({0:1,4:e,8:sq(e),9:1,12:sq(r)})
        eq=add(times(h,h,h),times({4:e},h,h),{0:1,9:1,12:sq(r)})
        assert all(n>=16 for n in eq)
        X=add({-3:r},times({-8:p},h,h))
        g=add({-4:sq(p),-2:p,-1:sq(p)})
        A=add(X,g,times(g,g))
        assert {n:x for n,x in A.items() if n<8}==add({-3:r,-1:sq(p),0:mul(p,sq(e))})
        v5=times({-20:1},h,h,h,h,h)
        T=add(times({0:mul(sq(r),e)},v5),times(X,g),times(g,g,A))
        red={n:x for n,x in reduce_poles(T).items() if n<=-5}
        assert red==add({-5:mul(sq(r),e)})
        for d in range(1,4):
            high=reduce_poles(times({0:d},v5))
            assert {n:x for n,x in high.items() if n<=-5}=={-11:d,-5:d}
            z=mul(sq(r),sq(d))
            assert not times(h,h,{0:1,5:z}).get(11,0)
            assert trace(mul(d,z))==trace(sq(r))
            assert trace(mul(mul(sq(r),e),z))==trace(mul(p,sq(d)))
            count+=1
    assert count==36
    return count

if __name__=='__main__':
    print(run(),'tower and probe combinations')
