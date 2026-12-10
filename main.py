"""Detect missing sequence ranges, repeated sequence numbers and out-of-order workflow events by stream."""
import argparse, json, math, re
from pathlib import Path

def require(ok):
    if not ok: raise ValueError('Invalid input schema or value')

def integer(x, low=0, high=10**12):
    require(type(x) is int and low <= x <= high)
    return x

def label(x):
    require(isinstance(x,str) and 0 < len(x) <= 200 and x.strip()==x and all(c.isprintable() for c in x))
    return x

def rows(x, maximum=10000):
    require(isinstance(x,list) and len(x)<=maximum)
    return x

def fields(x, keys):
    require(isinstance(x,dict) and set(x)==set(keys.split()))
    return x

from collections import defaultdict, Counter
def analyze(p):
    fields(p,'events'); groups=defaultdict(list)
    for r in rows(p['events']):
        fields(r,'stream sequence'); groups[label(r['stream'])].append(integer(r['sequence'],1))
    result={}
    for k,seq in sorted(groups.items()):
        counts=Counter(seq); missing=[]; previous=0
        for n in sorted(counts):
            if n>previous+1: missing.append([previous+1,n-1])
            previous=n
        result[k]={'missing_ranges':missing,'duplicates':sorted(n for n,c in counts.items() if c>1),'out_of_order':sum(b<a for a,b in zip(seq,seq[1:]))}
    return {'streams':result,'event_count':len(p['events'])}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path)
    args=parser.parse_args()
    try:
        require(args.input.is_file())
        with args.input.open('rb') as f: data=f.read(4_000_001)
        require(len(data)<=4_000_000)
        result=analyze(json.loads(data))
        print(json.dumps(result,indent=2,allow_nan=False))
    except (ValueError,TypeError,KeyError,OSError,OverflowError,RecursionError):
        parser.exit(2,'Invalid input\n')
if __name__=='__main__': main()
