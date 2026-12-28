#!/usr/bin/env python3
"""Independent full finite primitive excess histogram and two-source quotient/wedge cancellation."""
from collections import defaultdict, Counter
from itertools import product
def need(k,m):
 if not k:raise RuntimeError(m)
def run():
 N=9;B=12;D=1;prims=[(1,2),(1,-1),(2,3),(3,-2)]
 opts=[[(k,l,r,s,a*b) for k,l in product(range(B//d+1),repeat=2) for r,a in ([(0,1)] if k==0 else [(0,t**k),(d,-t**k)]) for s,b in ([(0,1)] if l==0 else [(0,t**l),(d,-t**l)])] for d,t in prims]
 V={(0,0,0,0,(0,)*0):1}
 cells=[(j,d) for j,d in sorted({(k-l,d) for d,t in prims for k,l in product(range(B//d+1),repeat=2) if k!=l})];ix={c:j for j,c in enumerate(cells)}
 V={(0,0,0,0,(0,)*len(cells)):1}
 for (d,t),L in zip(prims,opts):
  Y=defaultdict(int)
  for (p,q,r,s,H),v in V.items():
   for k,l,u,w,c in L:
    i=p+d*k;j=q+d*l
    if i>B or j>B:continue
    M=list(H)
    if k!=l:M[ix[k-l,d]]+=1
    Y[i,j,r+u,s+w,tuple(M)]+=v*c
  V={k:v for k,v in Y.items() if v}
 Z={(p,r,s,H):v for (p,q,r,s,H),v in V.items() if p==q and any(H)}
 inv=defaultdict(int)
 # 1/R=(1-x)(1-xTT') / [(1-xT)(1-xT')]
 for i,j in product(range(B+1),repeat=2):
  for k,u in product(range(2),repeat=2):
   if i+j+k+u<=B:inv[i+j+k+u,i+u,j+u]+=(-1)**(k+u)
 E=defaultdict(int)
 for (p,r,s,H),v in Z.items():
  for (j,a,b),c in inv.items():
   if p+j<=B:E[p+j,r+a,s+b,H]+=v*c
 E={k:v for k,v in E.items() if v};shells=defaultdict(dict)
 for (p,r,s,H),v in E.items():shells[p,H][r,s]=v
 chk=0;ws=0;neg=0
 for (p,H),L in shells.items():
  M=sum(j*d*v for (j,d),v in zip(cells,H) if j>0);Q=sum(-j*d*v for (j,d),v in zip(cells,H) if j<0)
  hs=[sum(d*v for (j,d),v in zip(cells,H) if j==i and d>D) for i in [1,-1]]
  need(M==Q and 0<=min(hs)<=max(hs)<=M<=p,'actual centered support or separate-shore load')
  for l in range(p+1):
   need(sum(v for (r,s),v in L.items() if r==l)==0 and sum(v for (r,s),v in L.items() if s==l)==0,'histogram row/col not preserved by R quotient');chk+=2
  for m in range(1,B+1):
   if p>m:continue
   def direct(r,s):
    t=r+s
    if t>N:return 0
    return (r*s if p==m or t==N else 0)+min(m-p,max(0,N-t))
   def wedge(r,s):
    t=r+s
    return max(0,t-N)-max(0,N+p-t-m)+r*s*((t==N)+(p==m and t<N))
   v=sum(a*direct(r,s) for (r,s),a in L.items());u=sum(a*wedge(r,s) for (r,s),a in L.items())
   need(v==u,'complete signed actual shell R-wedge identity')
   if m>N and p<min(m-N,N/2):need(v==0,'wrong cutoff on macro wedge')
   neg+=u<0;ws+=1
 return len(E),len(shells),chk,ws,neg
if __name__=='__main__':print('PASS independent exact finite signed full-histogram R-quotient/support/two-wedge checks',run())
