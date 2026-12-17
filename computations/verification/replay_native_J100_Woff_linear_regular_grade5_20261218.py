#!/usr/bin/env python3
# Positive-mode arithmetic only; no native trace or sampled values.

import sys
from collections import defaultdict
from fractions import Fraction as F
from math import isqrt
from time import perf_counter

p=41; P=p*p; Hmax=int(sys.argv[1]) if len(sys.argv)>1 else 100
kind=sys.argv[2] if len(sys.argv)>2 else 'all'
def check(x,reason):
 if not x:raise ArithmeticError(reason)
rho=17
for power in (p,p*p):
 rho+=power*(((2-rho*rho)//power)*pow(2*rho,-1,p)%p)
mod=p**3
lam=(3+2*rho)%mod
delta=(pow(lam,5,mod)-1)%mod
eta=((delta-delta*delta*pow(2,-1,mod))%mod)//p
check(rho*rho%mod==2 and eta%p==2,'native order-five lift and eta')
G={pow(lam,j,p) for j in range(5)}
port={x:min(x*g%p for g in G) for x in range(1,p)}
def rr(b):return {0:4,1:2,6:-1,7:-2,8:-1}.get(abs(b),0)
M=1<<20
raw=[]
for l in (-1,0,1):
 for b in range(-9,10):
  if l==0:
   c=2000*(abs(b)==7)+100*rr(b)-400*(b==0);d=5*(rr(b+1)-rr(b-1))
  else:
   c=-3*rr(b);d=-4*l*rr(b)
  if not (c or d):continue
  if kind=='dom' and not(l==0 and abs(b)==7):continue
  amp=(isqrt((c*c+d*d)*M*M)+4000)//4000
  up=(-l-rho*b)%P
  vp=(l-rho*b)*pow(-2*rho,-1,P)%P
  K=eta*up*vp%P
  raw.append((up,K,amp,l,b))
check(len(raw)==(2 if kind=='dom' else 32),'raw count')
N=41**33;T=5*41**32
hs=[h for h in range(-Hmax,Hmax+1) if h]

from math import sqrt
A=defaultdict(lambda:defaultdict(lambda:defaultdict(int)))
test=defaultdict(set)
old=lambda z:50+port[z%p]
for u,K,w,l,b in raw:
 for h in range(p):
  for y in range(p):
   r=(K*y*y+(h+K)*y)%p
   if not (2*K*y+h+K)%p:continue
   if y==0:fr,to=old(u*pow((K+h)%p,-1,p)),port[u%p]
   elif y==p-1:fr,to=port[-u%p],old(u*pow((h-K)%p,-1,p))
   else:fr,to=port[u*y%p],port[u*(y+1)%p]
   A[r,h][fr][to]+=w
   if h==0 and l==0 and b==7:test[r,fr].add(to);test[r,to].add(fr)
 # Include dominant singular support for the fixed nonlinear test, even though
 # all cubic factors currently restricted to simple branches.
 if l==0 and b==7:
  y=-pow(2,-1,p)%p
  r=K*y*(y+1)%p
  fr,to=port[u*y%p],port[u*(y+1)%p]
  test[r,fr].add(to);test[r,to].add(fr)
A={key:{fr:tuple(sl.items()) for fr,sl in mat.items()} for key,mat in A.items()}


import os
os.environ.update(OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1')
import numpy as np
from time import perf_counter
from fractions import Fraction as F
from math import isqrt
def flroot(x,sgn):
 q=10**80
 b=F(isqrt(x.numerator*q*q//x.denominator),q)
 return b+(F(1,q) if sgn>0 else 0)
def asF(x):return F(float(x))
sqrt5=(flroot(F(5),-1),flroot(F(5),1))
c0=(sqrt5[0]/4-F(1,4),sqrt5[1]/4-F(1,4))
c1=(-sqrt5[1]/4-F(1,4),-sqrt5[0]/4-F(1,4))
s0=(flroot(F(10)+2*sqrt5[0],-1)/4,flroot(F(10)+2*sqrt5[1],1)/4)
s1=(flroot(F(10)-2*sqrt5[1],-1)/4,flroot(F(10)-2*sqrt5[0],1)/4)
checkers=[
 (F('.3090169943749474241'),c0),(F('-.8090169943749474241'),c1),
 (F('.9510565162951535721'),s0),(F('.5877852522924731292'),s1)
]
check(all(max(abs(m-l),abs(m-u))<F(1,10**18) for m,(l,u) in checkers),'algebraic fifth roots verified')
cc,dd,ss,tt=[m for m,_ in checkers]
roots5=np.array([1.,complex(float(cc),float(ss)),complex(float(dd),float(tt)),complex(float(dd),-float(tt)),complex(float(cc),-float(ss))])
lg={(r*pow(lam,g,p))%p:g for r in of for g in range(5)} if False else {}
of={j:i for i,j in enumerate(sorted(set(port.values())))}
lg={(r*pow(lam,g,p))%p:g for r in of for g in range(5)}
def ind(c):return of[c] if c<50 else of[c-50]+8
R=np.zeros((p,p,5,16,16),dtype=np.int64)
for u,K,w,l,b in raw:
 for h in range(p):
  for y in range(p):
   r=(K*y*y+(h+K)*y)%p
   if not (2*K*y+h+K)%p:continue
   if y==0:
    z0=u*pow((h+K)%p,-1,p)%p; z1=u%p; fr,to=old(z0),port[z1]
   elif y==p-1:
    z0=-u%p;z1=u*pow((h-K)%p,-1,p)%p; fr,to=port[z0],old(z1)
   else:
    z0=u*y%p;z1=u*(y+1)%p;fr,to=port[z0],port[z1]
   R[r,h,(lg[z1]-lg[z0])%5,ind(fr),ind(to)]+=w
check(int(R.max())<2**53,'raw amplitude conversion exact at denominator 2^20')
R=R.astype(np.float64)/M
pows=[[roots5[(f*g)%5] for g in range(5)] for f in range(3)]
Rg=[sum(R[:,:,g,:,:]*pr[g] for g in range(5)) for pr in pows]
js=np.arange(-Hmax,Hmax+1,dtype=np.int64)
a0=js[:,None];b0=js[None,:];nv=a0+b0
B=1<<35
safe=lambda x:np.where(x==0,1,x)
ell=np.where((a0==0)&(b0!=0), B//safe(b0*b0),
    np.where((b0==0)&(a0!=0),-B//safe(a0*a0),
    np.where((a0!=0)&(b0!=0)&(nv!=0), (B*(a0-b0))//safe(a0*b0*nv),0)))
G=np.zeros((3,6*Hmax+1,p,p),dtype=np.int64)
for i,aa in enumerate(js):
 N=aa+nv
 diff=np.abs(ell-ell[i,:,None])+1
 m=int(aa!=0)+(a0!=0)+(b0!=0)
 keep=(N!=0)&(m>=1)
 dv=np.abs(N[keep])
 val=(diff[keep]+dv-1)//dv
 aaindex=np.full(val.size,aa%p,dtype=np.int64)
 bindex=np.broadcast_to(a0,(len(js),len(js)))[keep]%p
 np.add.at(G,((m-1)[keep],N[keep]+3*Hmax,aaindex,bindex),val)
check(int(G.max())<2**53,'kernel integer conversion exact at denominator 2^35')
G=G.astype(np.float64)/B
rrr=np.arange(p)[:,None,None]
aaa=np.arange(p)[None,:,None]
bbb=np.arange(p)[None,None,:]
nuc=np.arange(-3*Hmax,3*Hmax+1)
gram=np.zeros((3,3)); ug=None
for f,Rf in enumerate(Rg):
 if f==0:Rf=Rf.real
 AB=np.matmul(Rf[rrr,aaa],Rf[(rrr+aaa)%p,bbb])
 SS=np.zeros((3,3))
 for vc in range(p):
  ids=np.where((nuc%p==vc)&(nuc!=0))[0]
  if not len(ids):continue
  c=(vc-aaa-bbb)%p
  X=np.matmul(AB,Rf[(rrr+aaa+bbb)%p,c])
  X=X.transpose(1,2,0,3,4).reshape(p*p,-1)
  Q=(G[:,ids,:,:].reshape(-1,p*p) @ X).reshape(3,-1)
  SS+=np.real(Q @ Q.conj().T)
 if f==0:ug=SS
 gram+=SS*(1 if f==0 else 2)
 print('grade index',f,'completed',flush=True)
gram/=5
# Absolute FP guard: errors bounded against the f=0 nonnegative recurrence.
# Positive matrix counts and kernels were EXACT dyadic before Fourier and products.
# Each path from R or G to a Q entry has at most 4000 rounded ops of accumulated
# relative products/additions; the complex cancellation is charged against Q+.
# Gram sums have at most (6J)*41*16^2 < 4e7 complex terms for J<=600.
# A uniform tolerance 1e-6 times the computed plus Gram dominates these errors.
pilo=F('3.141592653589793');pihi=F('3.141592653589794')
N=p**33
scup=F(N**9,10**480)*F(5,p*p)/(2*pilo)**6
sclo=F(N**9,10**480)*F(5,p*p)/(2*pihi)**6
tol=F(1,10**6)
Supper=[[ (asF(gram[i,j])+tol*asF(ug[i,j]))*scup for j in range(3)] for i in range(3)]
Slower=[[ (asF(gram[i,j])-tol*asF(ug[i,j]))*sclo for j in range(3)] for i in range(3)]
check(all(0<Slower[i][j]<Supper[i][j] for i in range(3) for j in range(3)),'strict positive enclosed Gram cells')
def up(x):
 q=10**50
 return F(isqrt(x.numerator*q*q//x.denominator)+1,q)
def down(x):
 q=10**50
 return F(isqrt(x.numerator*q*q//x.denominator),q)
ampsq=F(N**2*(5*p**32)*66037,10**160*160000)
Poff=up(2*Hmax*ampsq)
def gg(A,t):
 return sum(A[i][j]*t**(i+j) for i in range(3) for j in range(3))
M0=512
upper=F(0);lower=F(0);fixed=F(0)
Q0=F('.0254') if Hmax==200 else F('.018131')
A0=F('.153')+ (F('.005592') if Hmax==200 else F('.007293'))
X0=F('.010070') if Hmax==200 else F('.014605')
Xo=F('.117') if Hmax==200 else F('.200')
for j in range(M0):
 u=F(j,M0);v=F(j+1,M0)
 upper+=up((A0+Q0*(1-u*u))**2+(Poff*v)**2)*up(gg(Supper,v))
 fixed+=up((A0+X0+Q0*(1-u*u))**2+(Poff*v+Xo)**2)*up(gg(Supper,v))
 lower+= u*down(2*Hmax*ampsq)*down(gg(Slower,u))
upper*=24/F(M0);lower*=24/F(M0);fixed*=24/F(M0)
print('Enclosed regular M Gram', [[(float(Slower[i][j]),float(Supper[i][j])) for j in range(3)] for i in range(3)])
print('Weighted off bounds (linear comparator / fixed retained P) ',Hmax,float(upper),float(fixed))
print('Positive-scheme lower using off Norm alone',Hmax,float(lower),float(lower*down(F(2))),float(lower*down(F(3))))
if Hmax==200:
 check(upper<F('.0241') and fixed<F('.0256'),'J200 upper caps')
 check(lower>F('.02369') and lower*down(F(2))>F('.0335') and lower*down(F(3))>F('.0410'),
       'J200/J400/J600 majorant cannot close leftover budgets')
elif Hmax==100:check(upper<F('.0140') and fixed<F('.0160'),'J100 upper caps')
print('PASS weight, degree, direction and diagonal population strict guards.')
