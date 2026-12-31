"""Decode three normalized line probes, optionally with the centered standard root."""
from pathlib import Path
import argparse
import json
import csv


def decode(H3,H7,H11,W64=None):
    if any(not 0<=x<8 for x in (H3,H7,H11)):
        raise ValueError('each quotient must be an exponent from 0 through 7')
    p=H3
    q=(H3+H7)%8
    digit=(-3*p-q-H11)%8
    if q%2 or digit%4:raise ValueError('inconsistent level-one quotients')
    a,b,c=(q//2)%2,digit//4,p%2
    u,v=(4*(1+a+b+c)-p)%8,(4*a-q)%8
    i=(-(a+2*b)*u-(c^(a*b))*v)%8
    if W64 is not None and (not 0<=W64<64 or W64%8!=i):
        raise ValueError('standard root incompatible with this family')
    with Path(__file__).with_name('swan-seven.csv').open(encoding='ascii',newline='') as f:
        row,=[r for r in csv.DictReader(f) if
              tuple(int(r[z]) for z in ('a','b','c','U8','V8'))==(a,b,c,u,v)]
    if int(row['I8'])!=i or [int(row[z]) for z in ('H3','H7','H11')]!=[H3,H7,H11]:
        raise ValueError('table disagrees with the decoded digits')
    return {'family':row['family'],'a':a,'b':b,'c':c,'U8':u,'V8':v,'I8':i,
            'W64':[W64] if W64 is not None else list(range(i,64,8))}


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for field in ('H3','H7','H11'):ap.add_argument(field,type=int)
    ap.add_argument('W64',type=int,nargs='?')
    try:print(json.dumps(decode(**vars(ap.parse_args())),indent=2))
    except ValueError as e:ap.error(str(e))
