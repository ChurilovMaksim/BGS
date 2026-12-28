#!/usr/bin/env python3
"""Replay genuine horizontal projector partitions and nonlinear directed complete-fibre saturation on exhaustive small finite cyclic words."""
from itertools import product
from collections import defaultdict,Counter
from fractions import Fraction as F
import math
def need(k,m):
 if not k:raise RuntimeError(m)
def parts(x):
 m=len(x)
 if 2 not in x:return ('noF',)
 if 0 not in x:return ('noS',x.index(2))
 E=[]
 for i in range(m):
  if x[i] and not x[i-1]:
   j=0
   while x[(i+j)%m]:j+=1
   Fs=[k for k in range(j) if x[(i+k)%m]==2]
   if Fs:E.append((i,j,Fs[0]))
 return tuple(E)
def domains(sig,m):
 if sig==('noF',):return [set((0,1)) for _ in range(m)]
 if sig[0]=='noS':
  _,f=sig;return [set([1]) if i<f else set([2]) if i==f else set([1,2]) for i in range(m)]
 D=[set([0,1]) for _ in range(m)]
 for i,j,k in sig:
  D[(i-1)%m]={0};D[(i+j)%m]={0}
  for l in range(j):D[(i+l)%m]={1} if l<k else {2} if l==k else {1,2}
 return D
def part_test():
 cases=0;direct=0
 for m in range(3,9):
  groups=defaultdict(list)
  for x in product(range(3),repeat=m):groups[parts(x)].append(x)
  for sig,ws in groups.items():
   D=domains(sig,m);need(set(ws)==set(product(*D)),'coherent projector erasure/duplication');cases+=1
   for seed in range(2):
    edge=lambda i,a,b:((a*17+b*23+a*b*(i+1)+seed+3*i)%9)-4
    def w(x):return math.prod(edge(i,x[i-1],x[i]) for i in range(m))
    v=sum(map(w,ws))
    # Exactly multiply separate signed matrices with one fixed projection at each date.
    z=0
    for start in D[-1]:
     t={start:1}
     for i in range(m):t={b:sum(v*edge(i,a,b) for a,v in t.items()) for b in D[i]}
     z+=t[start]
    need(z==v,'signed matrix pin sector differs from the original path group');direct+=1
 return cases,direct
def sat():
 n=3;m=4;words=list(product(range(n),repeat=m));L=lambda d:tuple((6*x-d[i-1]-d[(i+1)%m])%n for i,x in enumerate(d))
 fs={d:L(d) for d in words};K=[d for d in words if not any(fs[d])];trueholes=0;cases=0
 for seed,budget in product(range(10),range(2)):
  def ok(d):
   r=fs[d];return sum((d[j-1]**2+d[j]**2+j+seed*d[j-1]*d[j])%n!=r[j] for j in range(m))<=budget
  T={d for d in words if ok(d)};R={fs[d] for d in T}
  full={d for d in words if fs[d] in R};lift={tuple((a+b)%n for a,b in zip(w,h)) for w in T for h in K};need(full==lift,'nonsaturated nonlinear rule');trueholes+=len(full-T);cases+=1
 need(trueholes>0,'failed to generate a wrong-fibre negative control')
 return cases,trueholes
if __name__=='__main__':
 k=F(1,10**7);g=k/220;d=F(1,10**12);need((g-d)/40>g/100>32*k*k and k/200>g,'phase exponents')
 print('PASS coherent disjoint projector partitions / signed trace contractions:',part_test(),'; kernel-translated nonlinear state calendars / genuine missing lifts before saturation:',sat(),'; exact three-frequency exponent slacks.')
