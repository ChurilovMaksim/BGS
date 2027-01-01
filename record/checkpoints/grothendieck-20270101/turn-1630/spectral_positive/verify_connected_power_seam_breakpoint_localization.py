#!/usr/bin/env python3
import json,math,itertools
from fractions import Fraction as Q
from pathlib import Path

def resp(N,m,p,a,b):
 if p>m:return 0
 L=a+b
 return min(m-p,max(N-L,0))+a*b*(int(L==N)+int(p==m and L<N))
def D(N,m,p,a,b,k):return sum((-1)**(i+j)*math.comb(k,i)*math.comb(k,j)*resp(N,m,p,a+i,b+j) for i in range(k+1) for j in range(k+1))
def w(m,N):return 16*max(Q(0),1-4*abs(Q(m,N)-Q(3,2)))**2
checks=low=weighted=0
for N in (17,31,53):
 for m in range(math.ceil(1.25*N),math.floor(1.75*N)+1):
  for p in (1,N//4,N//2,m-1,m):
   for k in (1,2,3,4):
    if p<k:continue
    for a in range(0,p-k+1,max(1,(p-k)//4)):
     for b in range(0,p-k+1,max(1,(p-k)//4)):
      val=D(N,m,p,a,b,k);L=a+b
      on_seam=N-2*k<=L<=N
      on_kink=N+p-m-2*k<=L<=N+p-m
      if k>=2 and not on_seam and not on_kink:assert val==0,(N,m,p,a,b,k,val)
      if p<=N//4:assert val==0;low+=1
      checks+=1
 # Independent weighted lower-kink discrete 2nd+ differences.
 for p in (1,N//4,N,N*3//2):
  for L in range(0,2*N):
   for k in (1,2,3):
    def H(L0):return sum(w(m,N)*max(N+p-L0-m,0) for m in range(p,math.floor(1.75*N)+1))
    d1=sum((-1)**j*math.comb(2*k,j)*H(L+j) for j in range(2*k+1))
    def aa(m):return w(m,N) if m>=p else Q(0)
    d2=sum((-1)**j*math.comb(2*k-2,j)*aa(N+p-L-1-j) for j in range(2*k-1))
    assert d1==d2;weighted+=1
# Exact median signed cumulative identity in simple rational piecewise constant example.
F=[Q(3),Q(-1),Q(2),Q(2),Q(8),Q(2)]
med=Q(2);lhs=sum(abs(x-med) for x in F)/len(F)
g=[Q(1) if x>med else Q(-1) if x<med else Q(0) for x in F]
zeros=[i for i,x in enumerate(g) if x==0]
for i in zeros:g[i]=-sum(g)/len([j for j in zeros if j>=i])
assert sum(g)==0 and max(abs(x) for x in g)<=1 and sum(x*y for x,y in zip(F,g))/len(F)==lhs
out={'status':'PASS','exact_finite_difference_strip_controls':checks,'exact_low_p_null_controls':low,'exact_weighted_lower_kink_controls':weighted,'median_signed_seminorm_example':str(lhs),'scope':'exact algebraic support and signed seminorm; no native amplitudes'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
