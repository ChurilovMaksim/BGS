#!/usr/bin/env python3
"""Independent integer ordered Poisson jets for the physical displacement −4, including absolute row singular constants."""
from itertools import product
from collections import defaultdict
from math import factorial,isqrt
import json

def ck(v,s):
 if not v:raise ArithmeticError(s)
seed={0:4,1:-2,-1:-2,7:2,-7:2,6:-1,-6:-1,8:-1,-8:-1} # four times r(q+1/2) momentum coefficient

def row(m):
 n=4*abs(m);sgn=1 if m>0 else -1;out=defaultdict(int)
 for word in product(seed,repeat=n):
  k=3*m-2-sum(word);x,z=k,-4;c=1
  for p in word:c*=seed[p]*(sgn*x-p*z);x+=p;z+=sgn
  X,Z=3*x-2*z,-4*x+3*z;ck((X,Z)==(2+m,-4),'direct complete integer inverse frequency at output');out[k]+=c
 return {k:v for k,v in out.items() if v}

def dynamic(m):
 r=4*abs(m);sgn=1 if m>0 else -1;out={}
 for k in range(3*m-2-8*r,3*m-2+8*r+1):
  v={k:1};z=-4
  for _ in range(r):
   nxt=defaultdict(int)
   for x,w in v.items():
    for p,s in seed.items():nxt[x+p]+=w*s*(sgn*x-p*z)
   v=nxt;z+=sgn
  a=v.get(3*m-2,0)
  if a:out[k]=a
 return out

def main():
 import mpmath as mp;mp.mp.dps=90;A=row(-1);B=row(1);ck(A==dynamic(-1) and B==dynamic(1),'word vs independently vector-iterated leading coefficients');v0=A.pop(-2,0);w0=B.pop(-2,0);u=sum(x*x for x in A.values());v=sum(x*x for x in B.values());w=sum(x*B.get(k,0) for k,x in A.items());d=u*v-w*w;disc=(u-v)**2+4*w*w;scale=(2*mp.pi)**4/(24*800**4);smax=scale*mp.sqrt((u+v+mp.sqrt(disc))/2);smin=scale*mp.sqrt(2*mp.mpf(d)/(u+v+mp.sqrt(disc)));ck(d>0 and A[-37]==69**4 and B[33]==1,'exact nonzero two-column edges and projected Gram positive')
 more=[]
 for m in (-3,-2,2,3):
  a=dynamic(m);r=abs(m);k=35*r-2 if m>0 else -35*r-2;expected=(35*r-34 if m>0 else 35*r+34)**(4*r);ck(a[k]==expected and min(a)>=3*m-2-32*r and max(a)<=3*m-2+32*r,'further independent extreme-jet support+amplitude');more.append(dict(m=m,row_size=len(a),left=min(a),right=max(a),extreme_nonzero=k))
 return dict(scope='exact physical one-step −4 inverse compressed Koopman coherent row jets from native oblique generator; finite proof inputs, not an all-clock trace',ordered_words=2*len(seed)**4,projected_input_counts=[len(A),len(B)],omit_constants_at_input_minus2=[str(v0),str(w0)],Gram_integers=dict(aa=str(u),ab=str(w),bb=str(v),det=str(d)),s2_normalized_classical_limit=mp.nstr(smax,50),s3_normalized_classical_limit=mp.nstr(smin,50),higher_DP=more)
if __name__=='__main__':print(json.dumps(main(),indent=2))
