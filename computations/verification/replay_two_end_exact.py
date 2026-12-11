#!/usr/bin/env python3
"""Exact centered endpoint reciprocity and an independent uniform Gram-Bessel arbitrary-test replay."""
from itertools import product
import random,json

def ck(ok,s):
 if not ok:raise ArithmeticError(s)
def u(l):
 s=[0,1]
 for _ in range(l-1):s.append(6*s[-1]-s[-2])
 return s
def ct(x,n):return (x+n//2)%n-n//2
def point(d,n,uv):
 l=len(d)-1;U=uv[l];v=uv[l-1];A=ct(d[0],n);B=ct(d[-1],n);r=[0]+[ct(6*d[j]-d[j-1]-d[j+1],n) for j in range(1,l)];t=U*d[1]-v*A-B-sum(uv[l-j]*r[j] for j in range(1,l));s=U*d[-2]-A-v*B-sum(uv[j]*r[j] for j in range(1,l));ck(not t%n and not s%n and (s-v*t)%(n*U)==0,'true raw b exit character and a entrance character in common Dirichlet group');return t//n%U

def main():
 rng=random.Random(301003);rows=[];terms=0
 for n,l in [(3,2),(3,3),(3,5),(5,3),(5,5),(7,4),(9,3)]:
  uv=u(l);seen=set()
  for d in product(range(n),repeat=l+1):seen.add(point(d,n,uv))
  rows.append(dict(N=n,length=l,all_difference_words=n**(l+1),occupied_labels=len(seen)))
 for n in (3,9,83,1009,65537,1000000007):
  for l in (2,3,7,21,81):
   uv=u(l);U=uv[l];v=uv[l-1];ck(all((uv[j]-v*uv[l-j])%U==0 for j in range(1,l)),'dual source concentration integral vector')
   for _ in range(100):point([rng.randrange(-7*n,7*n) for _ in range(l+1)],n,uv);terms+=1
 for n in [7,11,19,33]:
  for _ in range(80):
   a=[rng.randrange(-3,4) for _ in range(n)];b=[rng.randrange(-3,4) for _ in range(n)];b=[n*x-sum(b) for x in b];L=rng.randrange(-40,80);H=rng.randrange(1,70);J=rng.randrange(1,12)
   dot=lambda x,y,h:sum(z*y[(i+h)%n] for i,z in enumerate(x));r=[dot(b,b,h) for h in range(n)];mx=max(sum(abs(r[(j-k)%n]) for k in range(J)) for j in range(J));lhs=sum(dot(a,b,L+h)**2 for h in range(H));rhs=((H+J-1)//J)*dot(a,a,0)*mx;ck(lhs<=rhs,'arbitrary unknown test across shifted windows with actual autocorrelation Gram')
 projected=0;nu=u(100)
 for h in range(1,101):
  D=3*nu[h]-nu[h-1];ck(D%2==1,'odd D at all tested h');
  for k,l in product(range(-9,10),range(-1,2)):
   Z=4*nu[h]*k+D*l
   if Z!=0 and Z%4==0:
    a=-Z//4;ck(l==0 and a==-nu[h]*k and 3*a+D*k==-k*nu[h-1],'independent outgoing projection');projected+=1
 return dict(scope='exact physical raw two-end centered force records and dual integrality, outgoing matching and model-independent shifted-window Gram inequality',all_raw_difference_records=sum(x['all_difference_words'] for x in rows),all_raw_rows=rows,random_unreduced_grid_records=terms,exact_arbitrary_test_Gram_windows=320,outgoing_survivor_checks=projected)
if __name__=='__main__':print(json.dumps(main(),indent=2))
