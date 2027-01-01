#!/usr/bin/env python3
from fractions import Fraction as F
import random,json,math
from pathlib import Path
rng=random.Random(921071)
out={'status':'PASS','synchronous_chart_recurrence':0,'open_strip_area':0,'open_derivative':0,'same_clock':0,'terminal_positive_weight':0,'capacity_log_check':0}
for _ in range(500):
 M=rng.randint(2,12);D0=rng.randint(50,300)
 A=[(rng.randrange(M),rng.randrange(M)) for _ in range(M*M+1)]
 seen={}
 for j,x in enumerate(A):
  if x in seen:
   j1,j2=seen[x],j;break
  seen[x]=j
 ell=(j2-j1)*D0
 assert D0<=ell<=M*M*D0 and A[j1]==A[j2]
 p=(M*M+3)*D0*2;g=rng.randint(2,2*M)
 a,r=divmod(ell,g);fresh=[a+int(i<r) for i in range(g)]
 assert p-ell+sum(fresh)==p
 out['synchronous_chart_recurrence']+=1;out['same_clock']+=1
# Exact nonlinear q=1+c*u*s preserved by (lambda u,s/lambda),
# open reference x_in arbitrary, x_out different; compare area strips.
for _ in range(500):
 lam=5**rng.randint(1,4);c=F(rng.randint(-3,3),5)
 u0=F(rng.randint(1,3),100*lam);U0=lam*u0
 s0=F(rng.randint(1,3),100);S0=s0/lam
 u=U0+F(rng.randint(1,5),100);s1=S0+F(1,100);s2=s1+F(2,100)
 f_inv=lambda x:x/lam;g=lambda s:s/lam
 def A(u,s):return u*s+c*u*u*s*s/4
 def rect(u,v,s,t):return A(v,t)-A(u,t)-A(v,s)+A(u,s)
 first=rect(u0,u,s1,s2);second=rect(U0,u,g(s1),g(s2))
 assert second==rect(u0,f_inv(u),s1,s2)
 assert first-second==rect(f_inv(u),u,s1,s2)
 out['open_strip_area']+=1
 der=(u-f_inv(u))+c*s1*(u*u-f_inv(u)**2)/2
 assert der== (u-u0)+c*s1*(u*u-u0*u0)/2-((u/lam-u0)+c*s1*((u/lam)**2-u0*u0)/2)
 assert der>0
 out['open_derivative']+=1
w=lambda x:256*max(F(0),F(1,4)-abs(x-F(3,2)))**2
for N in range(5,151,2):
 for p in range(math.ceil(F(5*N,4)),math.ceil(F(7*N,4))):
  if F(7*N,4)-p>1:
   assert w(F(p+1,N))>=F(16,N*N)
   out['terminal_positive_weight']+=1
# asymptotic ratio k loglog k / N^a -> infinity for fixed a<1.
for a in (0.55,.7,.9,.99):
 L=10000 # logN
 logratio=(1-a)*L-math.log(L)+math.log(math.log(L))
 assert logratio>0
 out['capacity_log_check']+=1
out['scope']='finite synchronous recurrence, exact area strip, clock and endpoint algebra; not native orbit geometry'
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
