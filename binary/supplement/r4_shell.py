"""Exact length-two residue sums for R4-level-one.md, sections 4 and 5.

Each code a0+2*a1 represents a0+a1*t. Count the code of the argument
of the additive character after multiplication by t. No field libraries,
floating-point arithmetic, or evaluation of full local integrals.
"""
import json
from functools import reduce
from itertools import product
from operator import xor


def require(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def mul(*xs):
    value = 1
    for x in xs:
        value = (value * x) % 4
    return value


def inverse(x):
    require(x in (1, 3), ("nonunit", x))
    return x  # Both units square to one in both rings.


def run(ring):
    mixed = ring == "Z/4"

    def add(*xs):
        return sum(xs) % 4 if mixed else reduce(xor, xs)

    def neg(x):
        return (-x) % 4 if mixed else x

    def matrix_product(left, right):
        a, b, c, d = left
        e, f, g, h = right
        return (add(mul(a, e), mul(b, g)), add(mul(a, f), mul(b, h)),
                add(mul(c, e), mul(d, g)), add(mul(c, f), mul(d, h)))

    def matrix_inverse(mat):
        a, b, c, d = mat
        scale = inverse(add(mul(a, d), neg(mul(b, c))))
        return tuple(mul(scale, x) for x in (d, neg(b), neg(c), a))

    def differences(rows):
        for row in rows:
            require(row[0] == row[2], (ring, "nonzero even sum", row))
        return [row[1] - row[3] for row in rows]

    codes, units = range(4), (1, 3)
    identity = (1, 0, 0, 1)
    B = (0, neg(1), 1, neg(1))
    powers = (identity, B, matrix_product(B, B))
    require(matrix_product(powers[2], B) == identity, (ring, "B^3"))
    direct = [[0] * 4 for _ in powers]
    dual = [[0] * 4 for _ in powers]
    for i, power in enumerate(powers):
        for X in product(range(2), repeat=4):
            j = matrix_product(tuple(add(a, mul(2, b))
                                     for a, b in zip(identity, X)), power)
            j_inv = matrix_inverse(j)
            require(matrix_product(j, j_inv) == identity, (ring, j))
            BX = matrix_product(B, X)
            trace_term = mul(2, add(BX[0], BX[3]))
            _, b, c, d = j
            if d in units:
                phase = add(neg(mul(b, inverse(d))), c, d, trace_term)
                direct[i][phase] += 1
            for r, delta in product(codes, units):
                s = inverse(delta)
                rs = mul(r, s)
                head = (add(neg(1), neg(rs)), rs, s, neg(s))
                a, b, c, _ = matrix_product(head, j_inv)
                if a in units:
                    phase = add(r, neg(c), mul(b, inverse(a)), trace_term)
                    dual[i][phase] += 1
    den, num = differences(direct), differences(dual)
    require(den == [16, 0, 0], (ring, "elliptic direct", den))
    require(num == [0, 0, -64 if mixed else 64], (ring, "elliptic dual", num))

    scalar = []
    for e in (0, 1):
        # h=tH and w=c/t. The twist chi(uv) adds uv-1 to the code.
        direct_counts = [0] * 4
        dual_counts = [[0] * 4 for _ in range(2)]
        for u, v, w in product(units, units, codes):
            twist = add(mul(u, v), neg(1))
            lower = add(v, neg(w))
            if lower in units:
                phase = add(mul(u, inverse(lower)), neg(w), twist)
                direct_counts[phase] += 1
            for delta, h in product(units, codes):
                pivot = add(v, mul(h, w))
                if pivot not in units:
                    continue
                phase = add(delta, mul(h, add(mul(u, inverse(pivot)), neg(delta))),
                            mul(w, inverse(mul(u, v, delta))), neg(mul(2, e, w)), twist)
                dual_counts[h % 2][phase] += 1
        require(direct_counts == [0, 8, 0, 0], (ring, e, "scalar direct", direct_counts))
        require(dual_counts == [[16] * 4, [0, 32, 0, 0]], (ring, e, "scalar dual", dual_counts))
        scalar.append({"e": e, "direct": direct_counts, "dual_integral_H": dual_counts[0],
                       "dual_pole_H": dual_counts[1], "dual_supported": sum(map(sum, dual_counts))})
    return {"elliptic": {"direct_by_i": direct, "dual_by_i": dual,
                         "direct_differences": den, "dual_differences": num},
            "scalar": scalar}


if __name__ == "__main__":
    print(json.dumps({name: run(name) for name in ("Z/4", "F2[t]/t^2")}, indent=2))
