"""Recover a centered rank-eight Swan-six entry over a binary residue field.
Use standard and raw test exponents on exp(2 pi i/192), with Swan (ordinary conductor minus 8m).
"""
from pathlib import Path
import json, csv, argparse

def load_rows():
    with Path(__file__).with_name('swan-six-centered.csv').open(encoding='ascii',newline='') as f:
        return [{k:int(v) if k.endswith('_192') or k.startswith('sw_') else v
                 for k,v in row.items()} for row in csv.DictReader(f)]

def probe(row,name):
    return (8 if name=='line' else row['sw_'+name],row[name+'_192'])

def identify(rows,w,answers=()):
    if not 0<=w<192:
        raise ValueError('Use a standard exponent from 0 to 191.')
    pool=[r for r in rows if r['W_192']==w]
    if not pool:
        raise ValueError('Standard root absent from this table.')
    path=[]
    test='Cplus' if w%16==0 else 'R0'
    for answer in answers:
        if len(pool)<2:
            raise ValueError('Extra test data after identification.')
        pool=[r for r in pool if probe(r,test)==tuple(answer)]
        path.append(test)
        if not pool:
            raise ValueError('No candidate matches the '+test+' answer.')
        if len(pool)>1:
            if len(path)==2:
                raise ValueError('Ambiguous table after three tests.')
            for t in ('line','R0','R1','Cplus','Cminus'):
                if len({probe(r,t) for r in pool})==len(pool):
                    test=t
                    break
            else:
                raise ValueError('No separating test in this table.')
    if len(pool)==1:
        return {'tests':path,'match':pool[0]}
    return {'tests':path,'next':test,'remaining':len(pool)}

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('W',type=int,help='standard root exponent modulo 192')
    parser.add_argument('values',nargs='*',type=int,help='answer pairs SWAN ROOT192')
    args=parser.parse_args()
    if len(args.values) not in (0,2,4):
        parser.error('Supply up to two pairs.')
    try:
        print(json.dumps(identify(load_rows(),args.W,list(zip(args.values[::2],args.values[1::2]))),
                         indent=2))
    except ValueError as exc:
        parser.error(str(exc))
