#!/usr/bin/env python3
from fractions import Fraction as F
import json
from pathlib import Path
lo,hi=F(1816,10000),F(1817,10000)
w=lambda t:256*max(F(0),F(1,4)-abs(t-F(3,2)))**2
def V(l):
 return 256*(l*l*((7*l-F(5,4))**2+(8*l-F(5,4))**2+(F(7,4)-9*l)**2)+(1-l)**2*(2*l-F(1,4))**2)
assert V(lo)<F(8,3)<V(hi)
rational=0
for dr in range(-11,12):
 for ds in range(-2,3):
  if ds!=dr:
   assert not lo<=F(ds,ds-dr)<=hi
   rational+=1
# no represented limiting t at either kink interval endpoint
for r in range(12):
 for s in range(3):
  vals=(r*lo+s*(1-lo),r*hi+s*(1-hi))
  for t in (F(1,2),F(3,2)):assert not min(vals)<=t<=max(vals)
# exact bounds ensuring strict deviation
assert (F(1,2)-hi)*(F(1,2)+lo)>F(21,100)
assert (3*lo-F(1,2))*(F(3,2)-3*hi)>F(4,100)
assert (F(1,2)-2*hi)*(F(3,2)-4*hi)>F(1,10)
assert 2*(3*hi-F(1,2))*hi<F(2,100)
a,b=lo,hi
for _ in range(80):
 m=(a+b)/2
 if V(m)<F(8,3):a=m
 else:b=m
l=(a+b)/2
def Q(h,u):return (1-h)*u+h*u*u/2-u**3/3
h=F(1,2)-l
I=Q(h,h)
h=3*l-F(1,2);I+=Q(h,h)
h=4*l-F(1,2);I+=Q(h,l)-Q(h,h-l)
h=F(1,2)+2*l;I-=2*Q(h,3*l-F(1,2))
K=-256*I
rows=[]
for N in (10001,30001,100001):
 M=round(l*N);L=N-M
 pmap={}
 for r in range(12):
  for s in range(3):
   p=r*M+s*L
   if 0<p<=2*N:
    assert p not in pmap
    pmap[p]=(r,s)
 def A(a,r,s):
  if a<0 or a>=N:return 0
  if not s:return int(a<M)
  if not r:return int(a<L)
  return int(a<M)-int(a>=L)
 total=0
 for m in ((3*N+1)//2,(3*N+3)//2):
  for p,(r,s) in pmap.items():
   t=p+N-m
   if 0<=t<=N-3:
    for a0 in range(t+1):total+=(N-a0)*(N-(t-a0))*A(a0,r,s)*A(t-a0,r,s)
 kink=F(-256*total,2*N**3)
 actual=sum(w(F(m,N))*(M*int(m%M==0)+L*int(m%L==0))**2 for m in set([j*M for j in range(1,12)]+[j*L for j in range(1,3)]))/N**2
 rows.append({'N':N,'V':float(actual),'kink':float(kink)})
assert abs(rows[-1]['V']-8/3)<.001
assert abs(rows[-1]['kink']-float(K))<.01
out={'status':'PASS','excluded_small_rationals':rational,'lambda_approx':float(l),'kink_limit_approx':float(K),'Haar_kink':-224/3,'rows':rows}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
