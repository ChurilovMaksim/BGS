#!/usr/bin/env python3
"""Separate finite replay of mixed vacuum calendar products and literal scalar enclosures."""
import numpy as np, itertools, json
from fractions import Fraction as Q
from collections import Counter
import math
C=Counter();E={}
def ck(x,k):
 if not x:raise ArithmeticError(k)
 C[k]+=1
def near(x,y,k):
 er=float(abs(x-y));E[k]=max(E.get(k,0.),er);ck(er<3e-13*(1+abs(y)),k)
def tri(lo,hi):return (lo+hi)*(hi-lo+1)//2
def sq(n):return n*(n+1)*(2*n+1)//6
def w(N,H):
 x=Q(16*H,N)
 def part(a,b,u):
  return (x*x*(sq(b)-sq(a-1))-2*u*x*tri(a,b)+u*u*(b-a+1)) if a<=b else Q(0)
 return part(5*N//(4*H)+1,3*N//(2*H),20)+part(3*N//(2*H)+1,7*N//(4*H),28)
for n in range(1,33):
 N=41**n; T=5*N//41
 E0=w(N,1)/N**2+sum((Q(1,41**(2*j))-Q(1,41**(2*j+2)))*w(N,T//41**j) for j in range(n))
 ck(E0<24,'exact_full_bare_nested_sum')
 if 25<=n<=32:ck(Q(217401410448137149,10**16)<E0<Q(217401410448137151,10**16),'full_two_sided_bare_exact_all_final_eight')
 F=4-Q(16*N-12,N**3); D=Q(2,3)*F/N
 eps=Q(7,4)*Q(N**3,10**160)
 # max literal proper/imprimitive envelopes at 52 and at 2101
 if n==1: tail=Q(651,1000)**(2*52)*6*52+Q(1,10**30)
 else: tail=Q(4,10**30)
 rerr=E0*(21*eps+tail)
 ck(rerr<Q(55,10000),'whole_tower_radical_numeric_endpoint')
 if 25<=n<=29:ck(rerr<Q(2,10**17),'tight_radical_interval')
 if n==32:
  low=-F+D+Q(21714780514765,10**12)-E0-Q(1,10**18)-rerr
  high=-F+D+Q(24844021283391,10**12)-E0+Q(1,10**18)+rerr
  ck(low>Q(-404,100) and high<Q(-88,100),'n32_negative_both_sign_enclosure')
 if n<=24: ck(40*(8*n+1)*Q(82,5)*Q(22,7)/10**20 < Q(1,10**14),'literal_transport_to_raw_all_first24')
 # The Taylor truncation uses (1+u)^m <=1/(1-mu) at mu<1.
 s=Q(N,10**80);m=7*N//4; z=(2*s)**9
 ck(m*z<1 and N**2*m*z/(1-m*z)<Q(1,10**35),'all_32_taylor_operator_mixed_remainder')
g=Q(51); tail=1/Q(3,4)**2+1/Q(7,4)**2+1/Q(7,4)
ck(4+3800/g**2*tail<10,'small_displacement_circle_tail')
ck(84/g+3800/g**2*2<10,'large_displacement_circle_tail')
# Noncommutative test: the compressed free block is nilpotent, not zero.
for b in (2,3,4):
 n=b+1
 S=np.zeros((n,n),complex);S[0,0]=1
 for j in range(1,b):S[j+1,j]=1
 P=np.zeros_like(S);P[0,0]=1
 rng=np.random.default_rng(900+b)
 J=rng.uniform(-1,1,(n,n))+1j*rng.uniform(-1,1,(n,n));J[0,0]=0;J/=np.linalg.norm(J)
 s=.013;D=s*J+1j*.7*s*s*P;I=np.eye(n)
 for m in range(5,12):
  total=0j
  for mask in itertools.product((0,1),repeat=m):
   X=I
   for h in mask:X=X@(D if h else S)
   val=np.trace(X);total+=val
   if not any(mask):near(val,1.,'empty_calendar_keeps_single_vacuum');continue
   jj=[j for j in range(m) if mask[j]]; gaps=[(jj[(t+1)%len(jj)]-jj[t]-1)%m for t in range(len(jj))]
   if max(gaps)<b:continue
   q=gaps.index(max(gaps));cy=(mask+mask)[(jj[q]+1+gaps[q])%m:(jj[q]+1+gaps[q])%m+m]
   Y=I;z=1.;zeros=0
   for h in cy:
    if h:
     if zeros>=b:z*=Y[0,0];Y=I
     else:Y=Y@np.linalg.matrix_power(S,zeros)
     Y=Y@D;zeros=0
    else:zeros+=1
   z*=Y[0,0]
   near(val,z,'noncommutative_individual_vacuum_calendar_factorization')
  near(total,np.trace(np.linalg.matrix_power(S+D,m)),'full_noncommutative_direct_power_vs_all_calendars')
print(json.dumps({'source':'f45cdc7cf52636f1d11962f9f1a25e1e776e6d6278a85fdcc233fb6478a816bb','total':sum(C.values()),'counts':dict(sorted(C.items())),'max_errors':E},sort_keys=True,indent=2))
