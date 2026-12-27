#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != "__main__":
    raise RuntimeError("Run this independent verifier as a script.")
from fractions import Fraction as Q
from itertools import product
from math import prod, comb
import sympy as s
def mm(A,B,p=None):
 C=tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
 return tuple(tuple(x%p for x in row) for row in C) if p else C
I=((1,0),(0,1))
A=((3,4),(2,3))
R=((4,9),(19,43));S=((3,2),(1,1));V=((-5,19),(-24,91))
assert mm(V,S)==R
B=tuple(tuple(Q(R[i][j]+8*I[i][j],21) for j in range(2)) for i in range(2))
assert mm(mm(B,B),mm(B,B))==R
def order(A,p):
 x=A;d=1
 while x!=I:x=mm(x,A,p);d+=1;assert d<p*p+1
 return d
prime=0
for p in list(s.primerange(3,400)):
 d=order(A,p)
 ch=int(s.legendre_symbol(2,p))
 assert (p-ch)%d==0
 if ch==1:assert ((p-1)//2)%d==0
 else:assert ((p+1)//d)%2==1
 if p%20==1:assert ((p-1)//4)%order(R,p)==0
 prime+=1
# Root filters in Fejer identity: exact coefficients after averaging
fej=0
for L in range(1,15):
 for d in range(1,20):
  for m in range(-d*L,d*L+1):
   left=1-Q(abs(m//d),L) if m%d==0 and abs(m//d)<L else 0
   right=(1-Q(abs(m),d*L)) if m%d==0 and abs(m)<d*L else 0
   assert left==right
   fej+=1
# Falling-factorial balancing by exhaustive weak compositions.
def ff(k,r):return prod(range(k-r+1,k+1)) if k>=r else 0
def comps(K,d):
 if d==1:yield (K,);return
 for j in range(K+1):
  for x in comps(K-j,d-1):yield (j,)+x
crowd=0
for K in range(13):
 for d in range(1,6):
  t,z=divmod(K,d)
  for r in range(2,6):
   exact=(d-z)*ff(t,r)+z*ff(t+1,r)
   weaker=Q(max(0,K-(r-1)*d)**r,d**(r-1))
   assert exact>=weaker
   for cs in comps(K,d):
    assert sum(ff(j,r) for j in cs)>=exact
    crowd+=1
assert order(A,239)==7
t,z=divmod(239,7)
assert (7-z)*ff(t,3)+z*ff(t+1,3)==254694
assert Q(max(0,239-14)**3,239*49)==Q(11390625,11711)
assert Q(13,25*10**80)*239**2==Q(742573,25*10**80)
# Verify finite SL2 group partition independently from trace and determinant.
ranks=0
for p in (5,13,17,29,37,41):
 count={'center':0,'split':0,'nonsplit':0,'uni':0}
 for a,b,c in product(range(p),repeat=3):
  if a:
   ds=[(1+b*c)*pow(a,-1,p)%p]
  elif (1+b*c)%p==0:ds=range(p)
  else:continue
  for d in ds:
   t=(a+d)%p
   if b==c==0 and a==d and a in (1,p-1):cat='center'
   elif t in (2,p-2):cat='uni'
   elif pow((t*t-4)%p,(p-1)//2,p)==1:cat='split'
   else:cat='nonsplit'
   count[cat]+=1
 assert sum(count.values())==p*(p*p-1)
 assert count['center']==2
 assert count['split']==(p-3)*p*(p+1)//2
 assert count['uni']==2*(p*p-1)
 N=(p+1)//2
 for k in range(1,9):
  z=Q(2*N**(2*k)+count['split'])+Q(p*p-1,2**(2*k-1))*sum(comb(2*k,2*l)*p**l for l in range(k+1))
  D=z/(p*(p*p-1));assert D.denominator==1
  if k==1:assert D==1
  if k==2:assert D==Q(p+7,4)
  if k==3:assert D==Q((p+3)*(p*p+4*p+19),32)
  ranks+=1
# Congruence revsersor obstruction recurrence all periods.
v=[2,3]
for k in range(1,64):v.append(3*v[-1]-v[-2])
assert all((x%3==0)==(k%2==1) for k,x in enumerate(v))
assert all((x%7==0)==(k%4==2) for k,x in enumerate(v))
print('PASS prime orders',prime,'Fejer coefficient identities',fej,'balanced crowding counts',crowd,'group moment ranks',ranks)
