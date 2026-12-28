#!/usr/bin/env python3
"""Exact Fourier coefficient, finite Pell parameter and sector Gauss controls."""
from fractions import Fraction as Q
from pathlib import Path
import ast,argparse,json,math
p=argparse.ArgumentParser();p.add_argument('--repo',required=True,type=Path);a=p.parse_args()
def ck(ok,msg):
 if not ok:raise ArithmeticError(msg)
root=a.repo/'evidence/executions/20261228/legacy_batch105/trace208-v0/source'
T=ast.parse((root/'ghat_arb.py').read_text())
nodes=[v for v in T.body if isinstance(v,ast.FunctionDef) and v.name in ('rC','fdiag_exact')]
ns={'Fr':Q};exec(compile(ast.Module(body=nodes,type_ignores=[]),str(root/'ghat_arb.py'),'exec'),ns)
r={0:Q(1),1:Q(1,2),-1:Q(1,2),7:Q(-1,2),-7:Q(-1,2),6:Q(-1,4),-6:Q(-1,4),8:Q(-1,4),-8:Q(-1,4)}
C={k:(Q(1,2)*(abs(k)==7)+r.get(k,Q(0))/10-Q(1,10)*(k==0),-(r.get(k-1,Q(0))-r.get(k+1,Q(0)))/200) for k in range(-9,10)}
C={k:v for k,v in C.items() if any(v)}
ck(C==ns['fdiag_exact'](),'independently transcribed exact Fourier coefficients match original')
r0=min(i for i in range(49) if (i*i-2)%49==0);lam=3+2*r0;lami=pow(lam,-1,49);ck(lami==32,'canonical root branch')
x,y=1,0;count=0
for m in range(1,601):
 x,y=3*x+8*y,x+3*y
 ck(x*x-8*y*y==1,'Pell invariant')
 if m<5 or m%2==0 or m%3==0:continue
 h=math.isqrt((x-1)//2);ck(2*h*h==x-1 and y%h==0,'Pell h')
 yp=y//h;ck(h%2==yp%2==1 and h*h+1==2*yp*yp,'odd Pell factors')
 # s=-1, nu odd lift, source convention 196 nu − 1 = k h.
 nu=pow(196,-1,h);nu+=h if nu%2==0 else 0;k,rem=divmod(196*nu-1,h);ck(rem==0 and k%2,'resonance parity')
 u=pow(49,-1,8);v=(1-u*49)//8;kap=(-k*u*yp)%8
 B=((2*yp+h*r0)*pow(4,-1,49))%49
 gamma=(-k*v*2*B*(1-pow(lami,m,49)))%49
 ck(gamma==38 and math.gcd(1-pow(lami,m,49),49)==1 and kap%2==1,'original s=-1 law finite control')
 count+=1
# Z[z]/(z^4+1), exact squared length of the unnormalized Gauss sum.
def add(a,b):return [x+y for x,y in zip(a,b)]
def mon(k):
 k%=8;o=[0]*4;o[k%4]=1 if k<4 else -1;return o
def prod(a,b):
 c=[0]*4
 for j,x in enumerate(a):
  for k,y in enumerate(b):
   v=mon(j+k);c=add(c,[x*y*t for t in v])
 return c
for k in (1,3,5,7):
 for b in range(8):
  G=[0]*4
  for j in range(8):G=add(G,mon(k*j*j-b*j))
  conj=[0]*4
  for i,x in enumerate(G):conj=add(conj,[x*t for t in mon(-i)])
  ck(prod(G,conj)==([16,0,0,0] if b%2==0 else [0,0,0,0]),'Gauss exact norm')
print(json.dumps({'Fourier_coefficients':len(C),'finite_Pell_controls':count,'Gauss_norm_controls':32,'gamma':38,'lami':32,'s':-1},indent=2))
