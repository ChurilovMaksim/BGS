from math import gcd
from collections import Counter
cap=65536
ph0=list(range(cap+1))
for p in range(2,cap+1):
 if ph0[p]==p:
  for k in range(p,cap+1,p): ph0[k]-=ph0[k]//p
Ks=[k for k in range(1,cap+1,2) if k%7 and ph0[k]<=256]
top=max(Ks)*49
ph=list(range(top+1));mu=[1]*(top+1)
for p in range(2,top+1):
 if ph[p]==p:
  for k in range(p,top+1,p): ph[k]-=ph[k]//p;mu[k]*=-1
  for k in range(p*p,top+1,p*p):mu[k]=0
E={2:100,72:-50,98:900,128:-50,71:3,97:6,127:3}
bad=[];ne=0;minA,minPhi=10**30,1;arg=None
for e in [1,2]:
 L=7**e
 for K in Ks:
  N=L*K
  for z in range(2,L):
   if z%7==0: continue
   t=1+K*((z-1)*pow(K,-1,L)%L);assert t%K==1%K and t%L==z
   ne+=1; co=Counter()
   for j,c in E.items():
    co[j%N]+=c;co[-j%N]-=c;co[t*j%N]-=c;co[-t*j%N]+=c
   co={a:c for a,c in co.items() if c}
   A=0
   for a,c in co.items():
    for b,d in co.items():
     h=N//gcd(N,a-b);A+=c*d*mu[h]*(ph[N]//ph[h])
   assert A>=0
   if A==0: bad.append((N,z))
   elif A*minPhi<minA*ph[N]:minA,minPhi=A,ph[N];arg=N,z,A,ph[N]
assert len(Ks)==140 and max(Ks)==495 and ne==6440
assert bad==[(7,z) for z in range(2,7)]
assert arg==(35,6,2520,24)
print(len(Ks),'coprime conductors checked;',ne,'exact cases; zeros:',bad,'minimum positive scaled coefficients:',arg)
