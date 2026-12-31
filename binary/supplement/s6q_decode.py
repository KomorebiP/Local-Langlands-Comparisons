"""Lookup for the 280 centered torsion-two classes at rank eight, Swan six.

Each root is an exponent mod 96. Inputs are W and up to two pairs
(pair Swan, raw pair root). The function requests the next test or
returns the common family label with its centered lift.
"""
import argparse
import csv
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent
PROBES=('R0','Cplus','D','line')

def read(name):
    with (ROOT/name).open(encoding='utf8',newline='') as f:
        return list(csv.DictReader(f))

def library(side):
    if side not in ('split','arithmetic'):
        raise ValueError('unknown side')
    rows=read('swan-six-unequal.csv')
    eq={(u['coordinate'],u['quartic']):u for u in read('swan-six-equal.csv')
        if u['torsion']=='2' and u['status']=='formulas_agree'}
    out={}
    for row in rows:
        if row['torsion']!='2':
            continue
        name=row['coordinate']
        for w in range(int(row['I_24']),96,24):
            probes={'D':(12,(2*w+48*int(row['alpha']))%96),
                    'line':(8,4*int(row['line_24']))}
            for y in ('R0','Cplus'):
                r=eq[name,y]
                val=4*int(r[side+'_24'])+w*int(r['divide_by_standard_power'])
                probes[y]=(int(r['pair_swan']),val%96)
            out[name,w]=probes
    return out

def decode(table,w,answers=()):
    if not 0<=w<96:
        raise ValueError('W exponent outside 0..95')
    if len(answers)>2:
        raise ValueError('at most two test answers')
    pool={k:v for k,v in table.items() if k[1]==w}
    if not pool:
        raise ValueError('no such W in the torsion-two table')
    path=[]
    probe='D' if w%4==2 else 'Cplus'
    for sw,exponent in answers:
        if len(pool)==1:
            raise ValueError('answer supplied after identification')
        path.append(probe)
        pool={k:v for k,v in pool.items() if v[probe]==(sw,exponent)}
        if not pool:
            raise ValueError('answer inconsistent with table for '+probe)
        if probe=='D':
            probe='line' if (exponent-2*w)%96==48 else 'R0'
        else:
            probe='line' if sw==24 else 'R0'
    if len(pool)==1:
        return {'coordinate':next(iter(pool))[0],'W_96':w,'tests':path}
    if len(answers)==2:
        raise ValueError('ambiguous lookup')
    return {'next':probe,'remaining':len(pool),'tests':path}

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('W',type=int)
    parser.add_argument('values',type=int,nargs='*',help='successive pairs SWAN ROOT96')
    parser.add_argument('--side',choices=('arithmetic','split'),default='split')
    args=parser.parse_args()
    if len(args.values) not in (0,2,4):
        parser.error('supply zero, one or two pairs')
    try:
        print(json.dumps(decode(library(args.side),args.W,
            list(zip(args.values[::2],args.values[1::2])))))
    except ValueError as err:
        parser.error(str(err))
