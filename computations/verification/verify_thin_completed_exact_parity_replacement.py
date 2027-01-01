#!/usr/bin/env python3
"""Independent exact thin-completed row and continuum-polynomial checks.
Not the missing predecessor file, and not a proof of the physical asymptotic."""
if not __debug__:
 raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product
from math import comb,factorial,ceil
import json
sign=(-1,1)
corners=((0,0),(0,1),(1,0),(1,1))
def b(n,k):
 return comb(n,k) if 0<=k<=n else 0
def response(N,m,h,sh,c):
 a0,a1,a2=sh; out=Q(0)
 for j in range((N-a1-a2)//2+1):
  a=j+a1; bb=j+a2; q=m-a0-j
  for x,y in corners:
   d=x+y; A=a+h*x; B=bb+h*y; s=(-1)**d
   if A+B<=N and q>=0:out+=s*A*B*c(q,j)
   if A+B<N:
    qr=m-a0-N+j+a1+a2+h*d
    if qr>=0:out+=s*(N-A)*(N-B)*c(qr,j)
 return out
def full_row(N,m,j,h,sh,c,ref):
 a0,a1,a2=sh; a=j+a1;bb=j+a2
 if not ref:return h*h*c(m-a0-j,j)
 V1=N-a;V2=N-bb; q=m-a0-N+j+a1+a2
 f0=c(q,j);f1=c(q+h,j);f2=c(q+2*h,j)
 return h*h*f0-h*(V1+V2-2*h)*(f1-f0)+(V1-h)*(V2-h)*(f2-2*f1+f0)
def seam1(N,m,sh,c):
 a0,a1,a2=sh; H=N-a1-a2;L=H//2; q=m-a0-L;a=L+a1;bb=L+a2
 w=sum(full_row(N,m,j,1,sh,c,False)+full_row(N,m,j,1,sh,c,True) for j in range(L))
 if H%2:
  return w+c(q,L)-(a*bb+N)*(c(q,L)-c(q-1,L))
 return w+a*bb*(c(q,L)-c(q+1,L-1))
counts=dict(exact_h1=0,even_branch=0,odd_branch=0,wrong_parity_detected=0,strict_loss=0,full_row_h=0,full_shift_diff=0,continuum_rows=0,continuum_cutpair=0)
for N in range(13,64):
 for a1,a2 in product(range(4),repeat=2):
  sh=(2,a1,a2);m=N*3//2; L=(N-a1-a2)//2
  c=lambda q,j: Q(2*q*q*j+3*q-j*j+2)
  exact=response(N,m,1,sh,c);short=seam1(N,m,sh,c)
  assert exact==short;counts['exact_h1']+=1
  H=N-a1-a2;a=L+a1;bb=L+a2;q=m-2-L
  full=sum(full_row(N,m,j,1,sh,c,False)+full_row(N,m,j,1,sh,c,True) for j in range(L))
  odd=c(q,L)-(a*bb+N)*(c(q,L)-c(q-1,L));even=a*bb*(c(q,L)-c(q+1,L-1))
  assert odd!=even; assert exact!=(full+(even if H%2 else odd))
  counts['wrong_parity_detected']+=1
  counts['odd_branch' if H%2 else 'even_branch']+=1
for N,h,a1,a2 in product(range(11,28),range(1,6),range(3),range(3)):
 # The number of combined copies at a given degree is 2 below, 1
 # exactly, 0 above. Full range in j ensures all boundary positions.
 def count(j,dd,H):return int(2*j+a1+a2+dd<=N)+int(2*j+a1+a2+dd<N)
 for delta in range(3):
  pre=sum(count(j,h*delta,h)-count(j,h*delta+2-delta,h-1) for j in range(-N,N+1))
  assert pre==2-delta
  counts['strict_loss']+=1
 # Verify h/h−1 finite-difference identities with no cutoff.
 f=lambda q: q**4-3*q+2;q=N-h
 D=lambda q,h:f(q+h)-f(q);DD=lambda q,h:f(q+2*h)-2*f(q+h)+f(q)
 assert h*D(q,h)-(h-1)*D(q+1,h-1)==D(q,h)+(h-1)*D(q,1)
 assert DD(q,h)-DD(q+1,h-1)==D(q+2*h-1,1)-D(q,1)
 counts['full_shift_diff']+=2
 c=lambda q,j:Q(q*j+q*q-j+1)
 for j in (0,1):
  for ref in (0,1):
   a0=2;m=2*N;A=j+a1;B=j+a2;q=m-a0-j
   direct=sum((-1)**(x+y)*(A+h*x)*(B+h*y)*c(q,j)for x,y in corners)
   refl=sum((-1)**(x+y)*(N-A-h*x)*(N-B-h*y)*c(m-a0-N+j+a1+a2+h*(x+y),j)for x,y in corners)
   assert full_row(N,m,j,h,(a0,a1,a2),c,ref)==(refl if ref else direct)
   counts['full_row_h']+=1
# Exact continuum of a monomial on each segment.
def integral(a,b,t,sgn,mult):
 r=Q(0)
 for i in range(a+1):
  for j in range(mult+1):
   z=i+b+j+1
   r+=comb(a,i)*t**(a-i)*sgn**i*comb(mult,j)*(-1)**j*Q(1,2)**z/z
 return r
def mono_response(a,b,t,even):
 out=integral(a,b,t,-1,0)+integral(a,b,t-1,1,0)
 if a:out-=2*a*integral(a-1,b,t-1,1,1)
 if a>=2:out+=a*(a-1)*integral(a-2,b,t-1,1,2)
 if a:out-=Q(a,4)*(t-Q(1,2))**(a-1)*Q(1,2)**b
 if even and b:out+=Q(b,4)*(t-Q(1,2))**a*Q(1,2)**(b-1)
 return out
max_scaled=Q(0);max_cut=Q(0)
for N in [251,1009,4001,12007]:
 d=ceil(N**(2/3)/4);m=3*N//2;t=Q(m,N)
 for k,r in [(3,0),(3,1),(4,2),(4,3),(5,1),(6,3)]:
  l=k-r; f=Q(1,N**k)
  def c(q,j):
   return f*(factorial(l)*factorial(r)*b(q-l*d-1+l,l)*b(j-r*d+r,r)+factorial(l-1)*factorial(r+1)*b(q-(l-1)*d-1+l-1,l-1)*b(j-(r+1)*d+r+1,r+1))
  def cut(q,j):
   return f*k*factorial(l-1)*factorial(r)*b(q-l*d+l-1,l-1)*b(j-r*d+r,r)
  for sh in [(0,0,0),(2,1,0),(3,1,3)]:
   got=response(N,m,1,sh,c)/N
   target=mono_response(l,r,t,(N-sh[1]-sh[2])%2==0)+mono_response(l-1,r+1,t,(N-sh[1]-sh[2])%2==0)
   scale=abs(got-target)*N/(d+sum(sh)+1)
   max_scaled=max(max_scaled,scale);assert scale<100
   counts['continuum_rows']+=1
   diff=(response(N,m,d,sh,cut)-response(N,m,d-1,tuple(x+1 for x in sh),cut))/N
   rate=abs(diff)*N/(d+sum(sh)+1);max_cut=max(max_cut,rate);assert rate<100
   counts['continuum_cutpair']+=1
assert all(counts.values())
print(json.dumps(dict(counts=counts,max_scaled_principal=float(max_scaled),max_scaled_cutpair=float(max_cut),scope='exact rational rows, parity and finite polynomial continuum; no true W6 limit',status='PASS'),sort_keys=True))
