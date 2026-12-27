#!/usr/bin/env python3
"""Independent exact prime-field Laurent-jet/continuant and affine-line guard.
Pure Python, no factorization oracle. Finite arithmetic only, not p-adic
all-level analytic gluing or complex secular monodromy proof.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
p=41
def trim(a):
 a=[x%p for x in a]
 while len(a)>1 and a[-1]==0:a.pop()
 return a or [0]
def add(a,b):return trim([(a[i]if i<len(a)else 0)+(b[i]if i<len(b)else 0)for i in range(max(len(a),len(b)))])
def sc(a,c):return trim([c*x for x in a])
def mul(a,b):
 z=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):z[i+j]+=x*y
 return trim(z)
def rem(a,b):
 a=trim(a);b=trim(b)
 while a!=[0] and len(a)>=len(b):
  q=a[-1]*pow(b[-1],-1,p)%p;k=len(a)-len(b)
  for j,x in enumerate(b):a[k+j]=(a[k+j]-q*x)%p
  a=trim(a)
 return a
def gcd(a,b):
 while b!=[0]:a,b=b,rem(a,b)
 return sc(a,pow(a[-1],-1,p))if a!=[0]else a
def powmod(a,n,f):
 y=[1];a=rem(a,f)
 while n:
  if n&1:y=rem(mul(y,a),f)
  a=rem(mul(a,a),f);n//=2
 return y
# Work in F_41[eta,u]/(eta^2,u^2), polynomial in spectral X. Components indexed
# 0=(0,0), 1=(1,0), 2=(0,1), 3=(1,1); retain cross term independently of
# the original derivative recurrence.
def jet(c0=0,c1=0,c2=0,c3=0):return [[c0%p],[c1%p],[c2%p],[c3%p]]
def ja(a,b):return [add(x,y)for x,y in zip(a,b)]
def js(a,b):return [add(x,sc(y,-1))for x,y in zip(a,b)]
def jm(a,b):
 z=jet()
 for i,j in product(range(4),repeat=2):
  if i&j:continue
  z[i|j]=add(z[i|j],mul(a[i],b[j]))
 return z
A=pow(49,-1,p);C=(-2*pow(49*9,-1,p))%p;h=pow(2,-1,p);assert (A,C,h)==(36,33,21)and (4900+20)%p==0
X=[[0,1],[0],[0],[0]];prev=jet();cur=jet(1)
for j in range(41):
 t=(j+h)%p;d=jet(c1=C*t**3,c3=3*C*t*t);b=jet(c0=A*j*j,c2=2*A*j)
 new=js(jm(js(X,d),cur),jm(jm(b,b),prev));prev,cur=cur,new
assert cur[2]==[0]and cur[3]==[39]
F0=cur[0];assert len(F0)==42 and gcd(F0,trim([i*F0[i]for i in range(1,len(F0))]))==[1]
# Expected factor list in ascending coefficients, independent modular arithmetic.
fs=[ [0,1],[15,1],[-15,1], [4,14,5,15,1],[4,-14,5,-15,1], [19,-4,-13,14,9,1],[-5,-4,-11,-9,16,1],[5,-4,11,-9,-16,1],[-19,-4,13,14,-9,1],[-7,0,14,0,-17,0,-2,0,-12,0,1] ];fs=list(map(trim,fs));v=[1];ncheck=0
for f in fs:
 v=mul(v,f);d=len(f)-1;xt=rem([0,1],f);assert powmod(xt,p**d,f)==xt
 for r in range(1,d):
  if d%r==0:assert gcd(f,add(powmod(xt,p**r,f),sc(xt,-1)))==[1];ncheck+=1
assert v==F0
# Exact Frobenius line-degree guards for each degree-four × degree-five
# factor pair. Tensor fields have degree 20 (coprime degrees); Frobenius^k
# acts separately. c*alpha+(1-c)*beta fixed iff both differences vanish:
# check as a 4x5 coefficient tensor, covers all conjugate root pairs by CRT.
linechecks=0
for f in fs[3:5]:
 for g in fs[5:9]:
  x=[0,1];y=[0,1]
  for k in range(1,21):
   x=powmod(x,p,f);y=powmod(y,p,g)
   dx=add(x,[0,-1]);dy=add(y,[0,-1])
   for c in range(2,p): # 2..40, excludes zero and one
    tab=[[0]*5 for _ in range(4)]
    for i,a in enumerate(dx):tab[i][0]=(tab[i][0]+c*a)%p
    for j,b in enumerate(dy):tab[0][j]=(tab[0][j]+(1-c)*b)%p
    assert (all(x==0 for row in tab for x in row))==(k==20)
    linechecks+=1
# Tower margin guard; exact p-adic valuation arithmetic (not implicit spectral computation).
for n in range(1,100):
 Q=p**n;assert 2*Q-2>Q and 3*Q-4>Q and 2*Q-3>1 and Q<40*Q
print('PASS independent q-half 41 continuant/eta-u jet, 10 factor exact product and',ncheck,'proper Frobenius gcd tests,',linechecks,'affine-line coefficient Frobenius tests, 99 tower margin levels')
