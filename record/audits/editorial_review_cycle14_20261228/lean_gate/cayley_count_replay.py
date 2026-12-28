#!/usr/bin/env python3
"""Independent exact integer K=23 collision replay, not the Lean proof."""
from collections import Counter
from pathlib import Path
import re, sys
N=461;K=23;a=23
def require(x,msg):
 if not x:raise RuntimeError(msg)
H=[pow(a,i,N) for i in range(K)];require(len(set(H))==K and pow(a,K,N)==1,'generator order')
# Inverse extended Euclidean algorithm, deliberately not Fermat powmod as in the Lean definition.
def inv(x):
 r0,r1=N,x%N;s0,s1=0,1
 while r1:q,r=divmod(r0,r1);r0,r1=r1,r;s0,s1=s1,s0-q*s1
 require(r0==1,'nonunit denominator')
 return s0%N
keys=[((u-1)*(v-1)*inv(v-u))%N for u in H for v in H if u!=1 and v!=1 and u!=v]
counts=Counter(keys);profile=[counts[t] for t in range(N)];energy=sum(c*c for c in profile);base=(K-1)*(2*K-5)
require(len(keys)==462 and sum(profile)==462,'pair/multiplicity mass');require(energy==1190 and energy>base==902,'energy/excess')
if len(sys.argv)>1:
 text=Path(sys.argv[1]).read_text();m=re.search(r'private def keys23Table : List Nat :=\s*\[([\d,\s]+)\]',text);require(m is not None,'no exact table');actual=list(map(int,re.findall(r'\d+',m.group(1))));require(actual==keys,'key table mismatch')
 k=re.search(r'private theorem counts23_exact : .*?=\s*\[([\d,\s]+)\]',text,re.S);require(k is not None,'no count profile');actualp=list(map(int,re.findall(r'\d+',k.group(1))));require(actualp==profile,'count profile mismatch')
print('PASS exact Euclidean inverse replay',N,K,a,'pairs',len(keys),'energy',energy,'forced baseline',base,'excess',energy-base)
