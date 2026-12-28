#!/usr/bin/env python3
"""Independent moving-charge wing chronology/true record TV and finite kernel saturation replay."""
import itertools as I, math, random
import numpy as np
from collections import defaultdict, Counter
def need(p,msg):
 if not p:raise RuntimeError(msg)
def force(d,n):return tuple((6*v-d[i-1]-d[(i+1)%len(d)])%n for i,v in enumerate(d))
def contacts(S,m):
 if not S:return 0
 return sum(((S[(i+1)%len(S)]-t)%m or m)<=2 for i,t in enumerate(S))
def add(x,y,n):return tuple((a+b)%n for a,b in zip(x,y))
def exhaust():
 test=partial=extra=holes=0
 # Odd composite N=9 and 5, plus 7 where L at m=3 has a nonzero kernel of size 49.
 for n,m,rad in ((3,4,1),(3,5,2),(5,3,1),(7,3,1),(9,3,1),(5,4,1),(7,4,1)):
  G=list(I.product(range(n),repeat=m));by=defaultdict(set)
  for d in G:by[force(d,n)].add(d)
  K=by[(0,)*m];E={d for d in G if sum(x!=0 for x in d)<=rad}
  T=[tuple((i+1)%n for i in range(m)),(1,)*m,(0,)*m];T=list(dict.fromkeys(T));orig={add(w,e,n) for w in T for e in E}
  saturated={add(d,k,n) for d in orig for k in K};image={force(d,n) for d in orig};pre=set().union(*(by[r] for r in image))
  need(pre==saturated and len(K)<=n**2,'whole-fibre equality false')
  if len(K)>1:
   need(len(saturated)>len(orig),'deliberately unsaturated control should miss lifts');holes+=len(saturated-orig)
  library=sorted({add(w,k,n) for w in T for k in K})
  counts=Counter()
  for d in saturated:
   compat=[(i,w) for i,w in enumerate(library) if sum(a!=b for a,b in zip(w,d))<=rad];need(compat,'missing first template')
   for i,w in compat:
    S=[t for t in range(m) if d[t]!=w[t]];A=[t for t in S if d[t]];need(contacts(A,m)<=contacts(S,m),'deleting cancelled-hole centers raised contact charge')
    if not A and any(d):extra+=1
   counts[compat[0][0]]+=1;partial+=max(0,len(compat)-1)
  need(sum(counts.values())==len(saturated),'first decoder over/under counted');test+=len(G)
 return test,partial,extra,holes
def rawwing(U,m,w,S,A,aux=False):
 n=len(U);p=np.indices((n,)*m,dtype=np.int8).reshape((m,-1));amps=U[p,np.roll(p,-1,axis=0)].prod(axis=0);base=list(w)
 for t in S:
  if t not in A:base[t]=0
 if aux:centers=[next(i for i,d in enumerate(base) if d)]
 else:centers=list(A)
 allow={t:([base[t]] if aux else [v for v in range(n) if v and v!=w[t]]) for t in centers}
 def states(t):
  return [(a,(a+z)%n) for z in (allow[t] if t in centers else [base[t]]) for a in range(n)]
 def edge(a,b):
  ta=states(a%m);tb=states(b%m)
  return np.array([[U[x,u]*U[y,v].conj() for u,v in tb] for x,y in ta])
 Q=[];hidden=set()
 for j,t in enumerate(centers):
  h=(centers[(j+1)%len(centers)]-t)%m or m;es=[edge(t+l,t+l+1) for l in range(h)]
  if h<=3:
   hidden.update((t+k)%m for k in range(1,h));B=es[0]
   for M in es[1:]:B=B@M
   Q.append(abs(B))
  else:
   u=max(1,(h-2)//5);hidden.update((t+l)%m for l in range(1,u+1));hidden.update((t+h-l)%m for l in range(1,u+1))
   B=es[0];C=es[h-u-1]
   for M in es[1:u+1]:B=B@M
   for M in es[h-u:]:C=C@M
   v=abs(B)
   for M in es[u+1:h-u-1]:v=v@abs(M)
   Q.append(v@abs(C))
 G=Q[0]
 for q in Q[1:]:G=G@q
 matrixTV=np.trace(G);vals=[];keys=[]
 rr=[t for t in range(m) if t not in hidden]
 for ag in I.product(*(allow[t] for t in centers)):
  d=base.copy()
  for t,z in zip(centers,ag):d[t]=z
  d=np.asarray(d);y=(p+d[:,None])%n
  vals.append(amps*U[y,np.roll(y,-1,axis=0)].prod(axis=0).conj());idx=np.zeros(p.shape[1],dtype=np.int64)
  for t in rr:idx=n*idx+p[t]
  for t in centers:idx=n*idx+y[t]
  keys.append(idx)
 vals=np.concatenate(vals);k,idx=np.unique(np.concatenate(keys),return_inverse=True)
 trueTV=np.sum(abs(np.bincount(idx,weights=vals.real)+1j*np.bincount(idx,weights=vals.imag)))
 need(abs(matrixTV-trueTV)<1e-10*max(1,trueTV),'translated/zero/hole wing record mismatch')
 return len(vals),len(k)
def large():
 n=41**70;dlt=10**75;w=n//(100*dlt);assertion=0
 for m in (60,101,132,161,197):
  D=9;s=m//D-2
  for seed in range(50):
   rng=random.Random(seed);d=[w]*m
   for i in range(s):d[D*i]+=rng.randint(1,w//4)
   r=[6*z-d[t-1]-d[(t+1)%m] for t,z in enumerate(d)]
   need(all(n//(100*dlt)<=k<n//dlt for k in r),'macroscopic/clean illustrative force not in physical regime')
   need(all(any(r[t]!=r[(t+q)%m] for t in range(m)) for q in range(1,m) if m%q==0),'illustrative complete fibre periodic')
   h=math.gcd(4,3**m-1);need(sum(pow(3,m-i,h)*v for i,v in enumerate(r))%h==0,'bad deck')
   assertion+=1
 return assertion
def main():
 c=exhaust();z=r=np.random.default_rng(133);raw=records=ncase=0
 for n,m in ((3,6),(3,8)):
  U=np.linalg.qr(z.normal(size=(n,n))+1j*z.normal(size=(n,n)))[0]
  for w,S,A,aux in [
      (([0,2,1,1,0,2,1,0])[:m],[0,2,3],[0,3],False),(([1,0,1,0,1,0,1,0])[:m],[0,2],[2],False),
      (([1,2,1,2,1,2,1,2])[:m],[1],[1],False),(([1,2,1,2,1,2,1,2])[:m],[],[],True),
      (([1,2,0,0,0,0,0,0])[:m],[0],[],True),(([0]*m),[0,1],[0,1],False),(([1]*m),[0,1,2],[0,1,2],False)]:
   a,b=rawwing(U,m,w,S,A,aux);raw+=a;records+=b;ncase+=1
 print(f'PASS {ncase} arbitrary mixed moving-template charge/auxiliary/hole raw TV checks ({raw} physical-form pairs, {records} resolved records); {c[0]} exhaustive cyclic offsets incl composite moduli; {c[1]} overlapping template hits safely deduplicated; {c[2]} nonzero auxiliary cases; {c[3]} explicit missing lifts if kernel saturation omitted; {large()} genuine all-coordinate macroscopic primitive clean zero-deck examples at N=41^70. Finite mechanisms only.')
if __name__=='__main__':main()
