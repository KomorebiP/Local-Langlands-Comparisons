"""Exact independent checks for the two extra binary coefficients in Section 18."""
from itertools import combinations, product
from functools import reduce
import json


def multiply(a, b):
    """Coefficient bits in increasing order. No truncation."""
    z = 0
    while b:
        if b & 1:
            z ^= a
        a, b = a << 1, b >> 1
    return z


def factors(*ps):
    return reduce(multiply, ps, 1)


def p(a):
    return 1 | (1 << a)


def q(a,b):
    return p(a) ^ (1 << b)


def order(x):
    assert x
    return (x & -x).bit_length()-1


def odd_word(b):
    if b == 3:
        return factors(p(2), q(1,3), q(2,3)), p(1)
    if b == 4:
        return factors(p(2), q(1,3), q(1,4)), q(3,4)
    if b == 6:
        return factors(q(1,2), q(4,5), q(3,6)), factors(p(1), p(2), p(5))
    a = (b+2)//2
    d = 2*b+1-2*a
    c,e = a+1, d-1
    assert a+2 <= d <= b and a+d == c+e
    return factors(p(c), p(e), q(a,d)), factors(p(a), p(d), q(c,e))


def generated(b, depth):
    """Full subgroup by positive multiplication in a finite unit group."""
    gens = {p(i) for i in range(1,b+1)} | {q(i,j) for i,j in combinations(range(1,b+1),2)}
    seen = {1}
    todo = [1]
    mask = (2 << depth)-1
    while todo:
        u = todo.pop()
        for g in gens:
            x = multiply(u,g) & mask
            if x not in seen:
                seen.add(x)
                todo.append(x)
    return seen


def sign(x):
    a,b,c,d,e = [(x>>i)&1 for i in range(1,6)]
    return (b*c) ^ (a*c) ^ (a*d) ^ e


def main():
    for b in range(3,513):
        x,y = odd_word(b)
        assert order(x ^ y) == 2*b+1
        u = factors(p(1),p(b))
        v = q(1,b)
        assert order(multiply(u,u) ^ multiply(v,v)) == 2*b+2
    sizes = {b:len(generated(b,2*b+2)) for b in range(1,7)}
    assert all(sizes[b]==2**(2*b+2) for b in range(3,7))
    units = range(1,128,2)
    for x,y in product(units,repeat=2):
        assert sign(multiply(x,y)) == sign(x)^sign(y)
    ker = {x for x in units if not sign(x)}
    assert generated(2,6)==ker and len(ker)==32 and sign(q(1,3))==1
    assert factors(q(1,2),q(1,2),q(1,2)) % 64 == multiply(q(1,3),p(5)) % 64
    print(json.dumps(dict(pivot_b=[3,512],subgroup_orders=sizes,
          rank_five_sign_products=len(units)**2,degree_two_index=64//len(ker),
          cubic_sign_exponent=sign(q(1,3))),indent=2))


if __name__ == "__main__":
    main()
