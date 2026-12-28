#!/usr/bin/env python3
"""Independent modular matrix-power/Counter replay of exact Lean witness tables."""
import argparse
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import re
p=8119
def require(ok,why):
    if not ok:
        raise RuntimeError(why)
def matmul(A,B):
    return tuple(tuple(sum(a*b for a,b in zip(row,col)) % p
                       for col in zip(*B)) for row in A)
def matpow(A,n):
    P=((1,0),(0,1))
    while n:
        if n&1: P=matmul(P,A)
        A=matmul(A,A)
        n//=2
    return P
def vectors():
    for j in range(12):
        A=matpow(((3,2),(4,3)),j)
        yield tuple(tuple(sum(a*b for a,b in zip(row,v))%p for row in A)
                    for v in ((2,4),(4,4)))
def parse(s,name):
    m=re.search(r'private def '+re.escape(name)+r'\s*:\s*List \(Int × Int\) :=\s*(\[.*?\])',s,re.S)
    require(m is not None,'missing table '+name)
    return [(int(a),int(b)) for a,b in re.findall(r'\((-?\d+),(-?\d+)\)',m.group(1))]
def main():
    ap=argparse.ArgumentParser();ap.add_argument('lean',type=Path);a=ap.parse_args()
    s=a.lean.read_text()
    V=list(vectors());require(V[-1]==V[0],'period')
    keys=[]
    for t,u in combinations(range(11),2):
        for i,j,e,f in product(range(2),range(2),(-1,1),(-1,1)):
            keys.append(tuple((e*x+f*y)%p for x,y in zip(V[t][i],V[u][j])))
    count=Counter(keys)
    unique=sorted(count);double=sorted(k for k,v in count.items() if v==2)
    require(keys==parse(s,'exactKeys'),'exact keys')
    require(unique==parse(s,'uniqueKeys'),'unique keys')
    require(double==parse(s,'doubles'),'double keys')
    require((len(keys),len(unique),len(double),max(count.values()))==(880,836,44,2),'counts')
    require((0,0) not in count,'zero key')
    require(Counter(unique+double)==count,'multiset equality')
    for i in range(16):
        require(Counter(k for k in keys if k[0]%16==i)==Counter(k for k in unique+double if k[0]%16==i),'bucket '+str(i))
    require(all(8119*a+b<8119*c+d for (a,b),(c,d) in zip(unique,unique[1:])),'order')
    print('PASS period 11; 880 keys; 836 distinct; 44 doubles; max multiplicity 2; no zero; 16 exact bucket permutations; literal tables agree')
if __name__=='__main__': main()
