"""Replay the finite parts of Fifty-seven.md. All phases use exp(2*pi*i*k/24).

The arithmetic formulas and imported comparisons are inputs, not conclusions
from this program. No Rankin-Selberg integral is computed by this file.
"""
from collections import Counter
import csv
import io
import json
import sys
from r4_shell import run as shell


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def powers(bits, polynomial):
    x, order = 1, (1 << bits) - 1
    ans = []
    for _ in range(order):
        ans.append(x)
        x <<= 1
        if x >> bits:
            x ^= polynomial
    check(x == 1 and sorted(ans) == list(range(1, order + 1)), 'not primitive')
    return ans


def trace(table, exponent):
    x = 0
    for j in range(len(table).bit_length()):
        x ^= table[(exponent << j) % len(table)]
    check(x in [0, 1], 'trace outside prime field')
    return x


def gauss_check():
    # Phi_15 = X^8-X^7+X^5-X^4+X^3-X+1
    phi = [1,-1,0,1,-1,1,0,-1,1]
    def reduce_poly(poly):
        v = poly[:] + [0] * max(0,8-len(poly))
        for d in range(len(v)-1,7,-1):
            lead = v[d]
            for k,b in enumerate(phi):
                v[d-8+k] -= lead*b
        return v[:8]
    tab = powers(4,0b10011)
    values = {}
    labels = (1,3,7)
    check(len({a*(1<<j)%15 for a in labels for j in range(4)}) == 12,'regular labels')
    for a in labels:
        v = [0]*15
        for j in range(15):
            v[-a*j%15] += (-1)**trace(tab, j)
        values[a] = reduce_poly(v)
    check(values[3]==[4]+[0]*7, 'order-five label')
    check([x+y for x,y in zip(values[1],values[7])]==[2]+[0]*7,'conjugate sum')
    v = [0]*15
    for j,x in enumerate(values[1]):
        for k,y in enumerate(values[7]):
            v[j+k] += x*y
    check(reduce_poly(v)==[16]+[0]*7, 'conjugate product')
    check(len({tuple(x) for x in values.values()})==3,'lack of separation')
    return values


def build():
    rows = []
    field = powers(2,0b111)
    def emit(row, column, sw4, sw2, conductor, phase, proof):
        r = 1 if column in ('1','chi') else 2
        exponent = conductor-4*r
        if r*sw4 != 4*sw2:
            check(exponent==max(r*sw4,4*sw2), ('unequal level',row,column))
        phase %= 24
        name = {0:'1', 12:'-1', 8:'zeta3', 16:'zeta3^-1',
                4:'-zeta3^-1',20:'-zeta3',9:'zeta8^3',18:'-i'}[phase]
        rows.append(dict(row=row,test=column,rank_test=r,swan_row=sw4,
                         swan_test=sw2,conductor=conductor,exponent=exponent,
                         phase_index_mod_24=phase,root=name,proof=proof))
    old = ('L1','L3','L7','X')
    torsion2 = ('B*','B0','B1','B2')
    small = ('Dchi','Tchi','S0','S1','S2')
    for row in old+torsion2+('P',):
        w = int(row=='X') if row in old else 2
        if row in torsion2:
            # a=c^a_exp and xi(c)=zeta3^i
            a_exp = int(row!='B*')
            i = int(row[-1]) if a_exp else 1
            z = 8*i*a_exp
            check((2*z+8*i*a_exp)%24==0,'root lift')
            emit(row,'T',w,0,12,2*z,'direct-equal')
            emit(row,'D',w,1,10+2*a_exp,8*i if a_exp else z+12,'direct-equal')
        if row=='P':
            u, g = 3,9
            check(3*u==g and 4*g%24==12 and 2*g%24==(12+2*u)%24,'orientation')
            for shift in (0,6,12,18):
                h = (g+3*shift)%24
                ratio = (g-h)%24
                check(4*ratio%24==0 and (shift+3*ratio)%24==0,'unramified shift')
            emit(row,'T',w,0,12,4*u,'quartic')
            emit(row,'D',w,1,11,g,'quartic-orientation')
            emit(row,'1',w,0,6,2*g,'quartic')
            emit(row,'chi',w,1,8,12+4*u,'quartic')
        for col in small:
            j = int(col[1]) if col.startswith('S') else 0
            phase = -4*8*j
            if row in torsion2 and col!='Dchi':
                b_exp = int(col.startswith('S'))
                correction = trace(field,a_exp-b_exp)^trace(field,a_exp-2*b_exp)
                check(correction==a_exp*b_exp,'rank-two exceptional sign')
                phase += 12*correction
            emit(row,col,w,2,16,phase,'direct-level-one' if row in old else 'quartic')
    check(len({(x['row'],x['test']) for x in rows})==len(rows)==57,'table shape')
    check(Counter(x['conductor'] for x in rows)=={6:1,8:1,10:1,11:1,12:8,16:45},'conductors')
    check(Counter(x['proof'] for x in rows)=={'direct-level-one':20,'direct-equal':8,
                                              'quartic':28,'quartic-orientation':1},'coverage')
    return rows


if __name__ == '__main__':
    rows = build()
    if sys.argv[1:]==['--csv']:
        buf=io.StringIO()
        writer=csv.DictWriter(buf,fieldnames=list(rows[0]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
        sys.stdout.buffer.write(buf.getvalue().encode('utf8'))
    else:
        check(len(sys.argv)==1, 'use --csv for spreadsheet format')
        print(json.dumps(dict(regular_gauss=gauss_check(),
                              shells={ring:shell(ring) for ring in ('Z/4','F2[t]/t^2')},
                              coverage=Counter(r['proof'] for r in rows),
                              arithmetic_targets=rows),indent=2))
