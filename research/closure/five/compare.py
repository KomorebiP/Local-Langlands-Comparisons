"""Exact comparison of the 16 Swan-five families in Z[zeta_8]."""

import argparse
import csv
from itertools import product


def character(depth, odd):
    # Unique collected form using 1+w^i once for each i. Squaring doubles i.
    val = {1: 0}
    for i in range(1, depth + 1):
        j = i
        while j % 2 == 0:
            j //= 2
        increment = (i // j) * odd.get(j, 0)
        val.update({(x ^ (x << i)) % (2 << depth): (v+increment) % 8
                    for x, v in val.items()})
    assert len(val) == (1 << depth)
    return lambda x: val[x % (2 << depth)]


def norm_pullback(s, e, d=0):
    line = character(s, {1:e, 3:d})
    return {i: (3 * line(1 ^ (1 << (i//3))) if i % 3 == 0
                else line(1 ^ (1 << i))) for i in range(1, 3*s + 1, 2)}


def gauss(m, odd):
    # Tate sum at conductor ideal (w), prime value 1. Omit positive powers of 2.
    chi = character(m, odd)
    assert chi(1 ^ (1 << m)) == 4
    hist = [0]*8
    for unit in range(1, 2 << m, 2):
        hist[(4*(unit >> m) - chi(unit)) % 8] += 1
    return tuple(hist[j]-hist[j+4] for j in range(4))


def quotient(a, b):
    assert any(b)
    c = list(b)
    for j in range(8):
        if tuple(c) == a:
            return j
        c = [-c[-1]] + c[:-1]
    raise ArithmeticError((a,b))


def response(i, d):
    eta = {1:i, 3:4*d, 5:4}
    def pairing(s, e, p=0):
        z = norm_pullback(s, e, 4*p)
        twist = {k: eta.get(k, 0)+z.get(k, 0) for k in set(z)|set(eta)}
        m = max(5,3*s)
        return quotient(gauss(m, twist), gauss(m, eta if s==1 else z))
    char = character(5, eta)
    D = -char(1+2*(i%2)+4*d)
    assert quotient(gauss(5, eta), (8,0,0,0)) == D % 8
    # The logarithmic term in H_(Y,1) sends the split v to xi(1+u)=1/v.
    return (3*D % 8, pairing(1,4), pairing(2,6), pairing(2,2),
            *(pairing(3,e,1) for e in range(0,8,2)), 4*d)


def split(a,b,j):
    assert j%2 == a
    return tuple(k%8 for k in (5*j*(a+2*b), -2*j+4*a*(1+b),
             *(-j+e*(b-1)+4*b*(1+a) for e in (2,6)),
             *(4*(a+(a+b)*((e//2)%2)) for e in range(0,8,2)),
             4*(a+b)))


def check_companion(path, table):
    with open(path, newline='', encoding='utf-8') as data:
        rows = list(csv.DictReader(data))
    assert len(rows) == 128
    lifts = set()
    for row in rows:
        label = tuple(int(row[name]) for name in ('a', 'b', 'U8'))
        a, b, j = label
        key = table[label]
        W = int(row['W64'])
        z = int(row['z64'])
        assert W % 8 == key[0] and W == (32*a + 5*z) % 64
        assert z % 8 == j*(a + 2*b) % 8
        assert int(row['D8']) == key[1]
        assert int(row['Bstar8']) == int(row['Pcenter8']) == 2*key[1] % 8
        assert int(row['Bj8']) == 3*key[1] % 8
        for name, index in (('cubic_plus8', 2), ('cubic_minus8', 3),
                            ('quartic_self8', 4), ('quartic_other8', 5),
                            ('level1_R1_8', 8)):
            assert int(row[name]) == key[index]
        lifts.add((label, W))
    assert len(lifts) == 128
    print('All 128 recorded lifts agree.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--companion', help='optional path to swan-five.csv')
    args = parser.parse_args()
    table = {}
    for i,d in product(range(8),range(2)):
        a = i % 2
        b = (a+d) % 2
        j = (4-i if a else i+4*(1-b)) % 8
        k = response(i,d)
        assert k == split(a,b,j), (i,d,k,(a,b,j))
        table[a,b,j] = k
    assert len(table) == 16
    assert len({k[2:4] for k in table.values()}) == 16
    print('16 families, 16 distinct cubic signatures, 112 pair quotients verified.')
    if args.companion:
        check_companion(args.companion, table)
