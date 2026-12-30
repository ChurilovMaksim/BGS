#!/usr/bin/env python3
"""Finite exact Gaussian-integer tensor equality checks; not the native asymptotic proof."""
import argparse,itertools,json,math
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache

def require(c,msg):
 if not c:raise RuntimeError(msg)
Z=(0,0);ONE=(1,0)
def add(a,b):return(a[0]+b[0],a[1]+b[1])
def sc(a,n):return(a[0]*n,a[1]*n)
def mul(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a):return(a[0],-a[1])
def prod(a):
 x=ONE
 for y in a:x=mul(x,y)
 return x
def sumg(a):
 x=Z
 for y in a:x=add(x,y)
 return x
U2=[[(3,0),(4,0)],[(0,-4),(0,3)]] # scale 5 exact unitary
U3=[[(12,0),(-4,0),(-6,0)],[(0,-4),(0,6),(0,-12)],[(6,0),(12,0),(4,0)]] # scale 14 Householder times phases
@lru_cache(None)
def parts(k):
 if k==0:return ((),)
 out=[]
 for p in parts(k-1):
  out.append(p+((k-1,),))
  for j in range(len(p)):out.append(p[:j]+(p[j]+(k-1,),)+p[j+1:])
 return tuple(out)
def mu(p):return math.prod((-1)**(len(b)-1)*math.factorial(len(b)-1) for b in p)
def part_of(A):
 d={}
 for i,v in enumerate(A):d.setdefault(v,[]).append(i)
 return tuple(tuple(b) for b in d.values())
def coarse(p,q):return tuple(tuple(sorted(i for j in B for i in p[j])) for B in q)
def inv(pi):return tuple(pi.index(i) for i in range(len(pi)))
def path(U,x):return prod(U[i][j] for i,j in zip(x,x[1:]+x[:1]))
def shore_sum(U,p,pi,sign):
 n=len(U);m=len(pi);f={v:i for i,b in enumerate(p) for v in b};iv=inv(pi)
 ans=sumg(path(U,tuple(z[f[iv[t]]] for t in range(m))) for z in itertools.product(range(n),repeat=len(p)))
 return ans if sign==1 else conj(ans)
def case(U,m,signs,pis):
 r=len(signs);n=len(U);X=list(itertools.product(range(n),repeat=m));ws=[[(x,path(U,x) if s==1 else conj(path(U,x))) for x in X] for s in signs];E=defaultdict(lambda:Z)
 for rows in itertools.product(*ws):
  a=tuple(tuple(rows[j][0][pis[j][t]] for j in range(r)) for t in range(m));p=part_of(a);E[p]=add(E[p],prod(x[1] for x in rows))
 S={p:prod(shore_sum(U,p,pi,s) for pi,s in zip(pis,signs)) for p in parts(m)};checks=0;neg=0
 for p in parts(m):
  q=parts(len(p));require(S[p]==sumg(E[coarse(p,z)] for z in q),'unrestricted tensor quotient factorization')
  require(E[p]==sumg(sc(S[coarse(p,z)],mu(z)) for z in q),'joint exact composite Mobius inversion');checks+=1
  if r==2 and signs==(1,-1) and pis[0]==pis[1]:require(S[p][1]==0 and S[p][0]>=0,'natural pair coarse sum nonnegative')
  neg+=E[p][1]==0 and E[p][0]<0
 require(sumg(E.values())==prod(sumg(a for x,a in Xs) for Xs in ws),'rooted unmarked tensor total');return dict(E),S,checks,neg

def runs():
 checks=neg=0;cases=0;distinct_witness=0;align_witness=0
 for U,m,signs,pi2 in [(U2,3,(1,-1),(0,2,1)),(U2,4,(1,-1),(0,2,1,3)),(U3,4,(1,-1),(1,3,0,2)),(U2,5,(1,-1),(0,2,4,1,3)),(U2,4,(1,-1,1),(1,3,0,2)),(U2,3,(1,-1,1,-1),(1,0,2))]:
  ident=tuple(range(m));p0=(ident,)*len(signs);p1=tuple(ident if j%2==0 else pi2 for j in range(len(signs)));A,S,c,d=case(U,m,signs,p0);B,T,e,f=case(U,m,signs,p1);checks+=c+e;neg+=d+f;cases+=2
  align_witness+=sum(S[p]!=T[p] for p in S)
  distinct_witness+=sum(len(p)>len(U) and v!=Z for p,v in A.items())
 require(align_witness>0,'nonvacuous different date alignment witness');require(distinct_witness>0,'joint distinctness not separate distinctness');require(neg>0,'nonvacuous signed exact support terms')
 return cases,checks,neg,align_witness,distinct_witness

def weighted_checks():
 count=0;ineq=0
 for r,N in [(2,3),(2,5),(3,4),(3,9),(4,3),(4,7)]:
  den=math.isqrt(N**r);require(den*den==N**r,'rational tensor exponent')
  for k in range(1,8):
   t=Q(1,den);require(sum(abs(mu(p))*t**(k-len(p)) for p in parts(k))==math.prod(1+j*t for j in range(k)),'exact composite weighted Mobius');count+=1
 # Concrete rational macro parameter check; no limiting claim.
 for r in (2,4):
  for k in range(1,6):
   N=10**6*k if r==2 else 1000*k;den=math.isqrt(N**r)
   for m in range(2*k,2*k+4):
    S=sum(len(p)==k for p in parts(m)) if m<=9 else math.comb(m,k)*k**(m-k)
    W=Q(S*2**(r*m),den**(m-k))*math.prod(1+Q(j,den) for j in range(k));require(W<=Q(1,2)**m,'finite repeated-fraction concrete bound');ineq+=1
 return count,ineq

def adverse(mode):
 if mode=='bad-separate':
  A,_,_,_=case(U2,3,(1,-1),((0,1,2),)*2);require(all(v==Z for p,v in A.items() if len(p)>2),'wrong separate-shore distinctness')
 if mode=='bad-alignment':
  _,S,_,_=case(U2,4,(1,-1),((0,1,2,3),)*2);_,T,_,_=case(U2,4,(1,-1),((0,1,2,3),(0,2,1,3)));require(S==T,'wrong fixed alignment quotient graph')
 if mode=='bad-mobius':
  A,S,_,_=case(U2,3,(1,-1),((0,1,2),)*2);require(A==S,'wrong omit joint Mobius')
 if mode=='bad-sign':
  _,S,_,_=case(U2,3,(1,-1),((0,1,2),)*2);_,T,_,_=case(U2,3,(1,1),((0,1,2),)*2);require(S==T,'wrong conjugate tensor sign')
 raise RuntimeError('invalid implementation did not fail')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--adverse',choices=['bad-separate','bad-alignment','bad-mobius','bad-sign']);a=p.parse_args()
 if a.adverse:adverse(a.adverse)
 c,e,n,j,d=runs();w,b=weighted_checks();print(json.dumps(dict(tensor_cases=c,exact_quotient_and_mobius_patterns=e,signed_negative_patterns=n,alignment_difference_witnesses=j,joint_not_separate_distinct_witnesses=d,weighted_mobius_checks=w,repeated_fraction_rational_bounds=b),indent=2,sort_keys=True))
