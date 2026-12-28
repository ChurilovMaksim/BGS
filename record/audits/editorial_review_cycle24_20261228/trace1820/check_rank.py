#!/usr/bin/env python3
"""Exact finite algebraic sanity checks for TRACE1820; no native dynamics simulated."""
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random
R=Random(1820)
def dot(x,y):return sum((a*b for a,b in zip(x,y)),F(0))
def norm2(x):return dot(x,x)
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def matvec(M,x):return tuple(dot(row,x) for row in M)
def matmul(M,N):return tuple(tuple(dot(row,col) for col in zip(*N)) for row in M)
def eye(d):return tuple(tuple(F(int(i==j)) for j in range(d)) for i in range(d))
def transpose(M):return tuple(zip(*M))
def givens(d,i,j,t):
    c=(1-t*t)/(1+t*t); s=2*t/(1+t*t)
    M=[list(row) for row in eye(d)]
    M[i][i]=M[j][j]=c; M[i][j]=-s; M[j][i]=s
    return tuple(map(tuple,M))
def require(v,context):
    if not v: raise RuntimeError(context)
count=0
for d in [4,5,6,7]:
 for trial in range(21):
    # two fixed invariant axes; orthogonal Q acts on the rest.
    Q=eye(d)
    for k in range(4):
        i,j=R.sample(range(2,d),2);t=F(R.randint(1,5),R.randint(1,5))
        Q=matmul(givens(d,i,j,t),Q)
    require(matmul(transpose(Q),Q)==eye(d),'unitarity')
    for p in range(3,d):
      def P(x):return tuple(a if i<p else F(0) for i,a in enumerate(x))
      for trial2 in range(3):
       x=tuple(F(R.randint(-3,3),R.randint(1,5)) if 2<=i<p else F(0) for i in range(d))
       free=mon=x; cumulative=F(0); direct=F(0)
       for m in range(1,9):
          free=matvec(Q,free); qm=matvec(Q,mon); monnew=P(qm)
          cumulative+=norm2(sub(qm,monnew))
          direct+=norm2(sub(free,P(free)))
          mon=monnew
          require(cumulative==norm2(x)-norm2(mon),'exact monitor loss telescope')
          require(norm2(sub(free,mon))<=m*cumulative,'monitored loss/free telescope')
          require(norm2(sub(free,mon))<=m*direct,'free leakage/monitored telescope')
          require(norm2(sub(free,P(free)))<=m*cumulative,'true free exterior')
          loss=norm2(x)-norm2(mon)
          # | ||x||^2 - ||mon||^2 | <= 2||x|| ||free-mon||
          require(loss**2<=4*norm2(x)*norm2(sub(free,mon)),'covariance loss inequality')
          count+=1
print('PASS rational actual-compression analogues:',count)
# Spectral Markov/rank-cap extraction in loss eigenbasis, no commutativity
# required for application: use the diagonal of positive covariance in that basis.
cases=0
for d in range(2,14):
 for trial in range(200):
    diag=[F(R.randrange(15),50) for j in range(d)]
    losses=[F(R.randrange(20),20) for j in range(d)]
    cap=max(diag)
    threshold=F(R.randrange(1,20),20)
    good=[j for j,l in enumerate(losses) if l<=threshold]
    bad=[j for j,l in enumerate(losses) if l>threshold]
    tr=sum(diag); loss=dot(diag,losses)
    gm=sum(diag[j] for j in good); bm=sum(diag[j] for j in bad)
    require(gm+bm==tr,'trace partition')
    require(bm*threshold<=loss,'spectral Markov')
    require(gm<=cap*len(good),'positive covariance cap/rank')
    require(cap*len(good)>=tr-loss/threshold,'rank extraction')
    cases+=1
print('PASS positive spectral Markov/rank extraction:',cases)
# Rounded-center cumulative loss and explicit exponent inequalities at literal pin.
beta=F(1,2)+F(1,10**160); b=1/(1+F(1,10**70)); Dmin=F(2)-F(1,10**244)
require(beta<b,'rounding inverse-power spare')
require(beta*Dmin>1,'supercritical lower curve exponent <3')
require(1/Dmin<beta,'capped pressure lower range covers 1/D2')
# H in (1,2), κ=H-10^-159. Uniform simple bound via H<2:
require(beta-beta*F(1,2*10**159) < F(1,2)-F(15,10**161),'strict signed expansion spare')
print('PASS exact literal rational margins: 4')
# no-wrap geometry in scaled rational torus: L=(3,-4;-2,3), both norm <=7
# if each successive signed representative lies in |·|∞<=1/20, difference
# between L of previous rep and next has norm <=8/20 <1 and is an integral vector.
def center_num(a,M):return (a+M//2)%M-M//2
L=((3,-4),(-2,3));inv=((3,4),(2,3))
M=400;checks=0;kept=0
for a,b0 in product(range(-20,21),repeat=2):
 for S in [L,inv]:
    z=(a,b0)
    for j in range(1,5):
      z1=matvec(S,z); c=tuple(center_num(int(x),M) for x in z1)
      if max(map(abs,c))>20:break
      require(z1==c,'strict no-wrap')
      kept+=1
      z=c
    checks+=1
print('PASS signed no-wrap checks:',checks,'retained transitions',kept)
# Exact Q(sqrt2) for both-endpoint shrink, avoiding a floating eigenframe test.
def surd_sign(x):
    a,b=x
    if a==0: return (b>0)-(b<0)
    if b==0 or (a>0)==(b>0):return (a>0)-(a<0)
    t=a*a-2*b*b
    return ((t>0)-(t<0))*((a>0)-(a<0))
def surd_sub(x,y):return (x[0]-y[0],x[1]-y[1])
def surd_mul(x,y):return (x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def surd_abs(x):return x if surd_sign(x)>=0 else (-x[0],-x[1])
def surd_pow(x,n):
 a=(1,0)
 for i in range(n):a=surd_mul(a,x)
 return a
cnt=0
for M in (121,241,521):
 r=(M-1)//9
 for x in product(range(-r,r+1),repeat=2):
    pos=neg=x
    for h in range(1,5):
       pos=tuple(center_num(int(a),M) for a in matvec(L,pos));neg=tuple(center_num(int(a),M) for a in matvec(inv,neg))
       if max(map(abs,pos+neg))>r:break
       upper=surd_mul((r,r),surd_pow((3,-2),h))
       for val in [(x[0],-x[1]),(x[0],x[1])]:
          require(surd_sign(surd_sub(upper,surd_abs(val)))>=0,'exact two-ended eigenframe shrink')
          cnt+=1
print('PASS exact quadratic-field bilateral eigenframe bounds:',cnt)
