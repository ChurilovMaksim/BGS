#!/usr/bin/env python3
"""Independent exact binary/tensor/metric fixtures; no author code or repo writes.
All group tests use brute averaging over individual deck elements and compare with
row-rank relations. Metric tests use exact Hilbert tensor inner-product expansions.
Physical finite commutator/probe fixtures are numerical diagnostics, not the proof.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from functools import reduce
from itertools import product, combinations
from operator import xor
from fractions import Fraction as Q
from random import Random
import numpy as np
from math import sqrt,pi
def wt(x):return x.bit_count()
def parity(x):return wt(x)%2
def sums(C):return [reduce(xor,(v for j,v in enumerate(C) if b>>j&1),0) for b in range(1<<len(C))]
def span(rows):
 z={0}
 for r in rows:z |= {r^v for v in z}
 return z
def rank_by_span(rows):return len(span(rows)).bit_length()-1
def image_sign(C,d):return {sum(parity(v&y)<<j for j,v in enumerate(C)) for y in range(1<<d)}
def mass_avg(chars,d):
 return sum((-1)**sum(parity(y&v) for v in chars) for y in range(1<<d))
def keys(C,D,d):
 # Completely independent brute character orthogonality on all multisets of words.
 found=set()
 for j in range(1,D+1):
  from itertools import combinations_with_replacement
  for tup in combinations_with_replacement(range(len(C)),j):
   v=[C[i] for i in tup]
   m=mass_avg(v,d)
   assert m in (0,1<<d)
   if m:
    b=reduce(xor,(1<<i for i in tup),0);found.add(b)
 return found
def binary_fixtures():
 rng=Random(5192606);ncase=npatterns=nwords=0
 # all active supports in dimensions 1,2,3 plus random sparse d=4,5
 items=[]
 for d in range(1,4):
  allc=tuple(range(1,1<<d))
  items.extend((d,tuple(c for j,c in enumerate(allc) if mask>>j&1)) for mask in range(1<<len(allc)))
 for d in (4,5):
  for _ in range(24):
   C=tuple(sorted(rng.sample(range(1,1<<d),rng.randint(1,8))))
   items.append((d,C))
 for d,C in items:
  labelsum=sums(C);K=[b for b,v in enumerate(labelsum) if v==0];deck=image_sign(C,d)
  rkK=rank_by_span(K);assert len(K)==1<<rkK
  assert len(deck)==(1<<len(C))//len(K)
  for D in range(2,d+2):
   obs=keys(C,D,d)
   Ksmall=span([b for b in K if wt(b)<=D])
   assert span(obs)==Ksmall
   direct={b for b in range(1<<len(C)) if all(parity(b&v)==0 for v in obs)}
   expected={b for b in range(1<<len(C)) if all(parity(b&v)==0 for v in Ksmall)}
   assert direct==expected
   orbits={min(b^c for c in deck) for b in direct}
   assert len(orbits)==len(K)//len(Ksmall)
   assert (D<d+1 or len(orbits)==1)
   ncase+=1;npatterns+=1<<len(C);nwords+=len(obs)
 # extreme rank d+1 circuits, full supports and lower thresholds
 for d in range(2,9):
  C=tuple(1<<j for j in range(d))+((1<<d)-1,)
  K=[b for b,v in enumerate(sums(C)) if v==0]
  assert K==[0,(1<<(d+1))-1]
  assert len(span([b for b in K if wt(b)<=d]))==1
  assert len(span([b for b in K if wt(b)<=d+1]))==2
 return ncase,npatterns,nwords
def dot(x,y):
 return sum(a*b for a,b in zip(x,y))
def sign(y,c):return(-1)**parity(y&c)
def tdif(g,h,d,j):
 # HS tensor distance squared via the actual group average inner-product identity.
 return Q(sum((sum(sign(y,c)*dot(h[c],h[c]) for c in h))**j
             +(sum(sign(y,c)*dot(g[c],g[c]) for c in g))**j
             -2*(sum(sign(y,c)*dot(h[c],g[c]) for c in h))**j
             for y in range(1<<d)),1<<d)
def orbit_d2(g,h,d):
 return min(sum(sum((a-sign(y,c)*b)**2 for a,b in zip(h[c],g[c])) for c in g) for y in range(1<<d))
def constants(C,U,d,D,kappa,M):
 S=sums(C);K=[j for j,s in enumerate(S) if s==0];R=[b for b in K if b and wt(b)<=D]
 assert span(R)==set(K)
 thes=[Q(2)*kappa**wt(r)/(1+Q(2*wt(r))*M**(wt(r)-1)/kappa) for r in R]
 theta=min([kappa*kappa/2]+thes)
 bc={c:min(wt(b) for b,v in enumerate(S) if v==c) for c in U if c not in C}
 assert all(b<=D-1 for b in bc.values())
 A=1+Q(2*len(C))/kappa+sum((Q(2)/kappa)**b for b in bc.values())
 return A+Q(2)*M/theta,theta
def metric_fixtures():
 rng=Random(157013);n=small=large=fail=0
 # Exact rational Pythagorean anchor blocks and arbitrary nontrivial multiplicity.
 for _ in range(180):
  d=rng.randint(1,4);C=tuple(sorted(rng.sample(range(1,1<<d),rng.randint(1,min(6,(1<<d)-1)))))
  U=set(sums(C))-{0};k=rank_by_span(C);D=max(2,k+1)
  g={0:(Q(1,9),Q(2,9))}
  amplitudes=[]
  for c in U:
   if c in C:
    a=Q(rng.randint(1,5),10);amplitudes.append(a)
    g[c]=(a*Q(3,5),a*Q(4,5))
   else:g[c]=(Q(0),Q(0))
  kap=min(amplitudes);M=Q(100);cinv,th=constants(C,U,d,D,kap,M)
  typ=rng.randrange(3)
  h={}
  y=rng.randrange(1<<d)
  for c in g:
   if typ==0: # actual translate + arbitrarily small nonzero inactive directions
    h[c]=tuple(sign(y,c)*a+Q(rng.randint(-2,2),10**20) for a in g[c])
   elif typ==1: # independent sign branch
    s=rng.choice((-1,1));h[c]=tuple(s*a+Q(rng.randint(-1,1),10**10) for a in g[c])
   else: # distant arbitrary candidates
    h[c]=(Q(rng.randint(-5,5),5),Q(rng.randint(-5,5),5))
  assert sum(sum(abs(x) for x in a) for a in g.values())<=M
  assert sum(sum(abs(x) for x in a) for a in h.values())<=M
  eta2=max(tdif(g,h,d,j) for j in range(1,D+1));dd2=orbit_d2(g,h,d)
  assert eta2>=0 and dd2<=cinv*cinv*eta2
  small+=eta2<th*th;large+=eta2>=th*th;n+=1
 # Directional inactivity derivative: every surviving word has at least two inactive slots.
 for d,C,chi,D in [(2,(1,),2,4),(3,(1,2),3,2),(4,(1,2,4),7,3),(4,(1,2,4),8,5)]:
  assert all(reduce(xor,(C[i] for i in I),0)!=chi for r in range(min(D,len(C)+1)) for I in combinations(range(len(C)),r))
  g={c:(Q(1),) for c in C};g[chi]=(Q(0),)
  for p in (2,4,8):
   t=Q(1,10**p);h=dict(g);h[chi]=(t,)
   assert orbit_d2(g,h,d)==t*t
   eta2=max(tdif(g,h,d,j) for j in range(1,D+1))
   assert eta2/t**4<=Q(2)**(D+len(C)+3)
   fail+=1
 return n,small,large,fail
def weyl(v,N,q):
 p=np.arange(N);I=np.eye(N,dtype=complex);M=np.array([[1]],dtype=complex)
 for k,l in zip(v[:q],v[q:]):
  a=(-1)**((k*l)%2)*np.exp(2j*pi*(k*(p+pow(2,-1,N)*l))/N)
  W=a[:,None]*I[(p+l)%N,:]
  M=np.kron(M,W)
 return M
def response_fixtures():
 rng=np.random.default_rng(20261227);worst=0.0;mins=1e9;n=0;max_nt=0
 for q,N in [(1,5),(1,11),(1,41),(2,5),(2,7)]:
  dim=N**q;es=np.eye(2*q,dtype=int);Ws=[weyl(e,N,q) for e in es]
  # Support ±e_j, all have L=1 and s=4q.
  basis=[]
  for W in Ws:
   basis.extend([(W+W.conj().T)/sqrt(2),1j*(W-W.conj().T)/sqrt(2)])
  s=len(basis);C=7;M=2;T=1e-3;e=2*sqrt(2*q*s)*C*C*M*T
  P=[p for W in Ws for p in [(W+W.conj().T)/2,(W-W.conj().T)/(2j)]]
  assert abs(sum(np.linalg.norm(p)**2/dim for p in P)-2*q)<1e-10
  realify=lambda mats:np.concatenate([np.concatenate([p.real.ravel(),p.imag.ravel()])/sqrt(dim) for p in mats])
  L=np.column_stack([realify([1j*N*(A@p-p@A) for p in P]) for A in basis])
  sig=np.linalg.svd(L,compute_uv=False)
  assert sig[-1]>=4-1e-10
  mins=min(mins,sig[-1]);Linv=np.linalg.pinv(L)
  def F(x):
   A=sum(c*b for c,b in zip(x,basis));l,U=np.linalg.eigh(A)
   K=(U*np.exp(1j*N*T*l))@U.conj().T
   return Linv@realify([(K@p@K.conj().T-p)/T for p in P])
  for _ in range(7):
   a=rng.normal(size=s);b=rng.normal(size=s);a*=.5/np.linalg.norm(a);b*=.5/np.linalg.norm(b)
   ratio=np.linalg.norm(F(a)-F(b)-(a-b))/np.linalg.norm(a-b)
   assert ratio<=e*(1+1e-9)
   worst=max(worst,ratio/e);n+=1
  max_nt=max(max_nt,N*T)
 # Large N diagonal exact Weyl probe response, no dense N×N arrays required.
 # W_(1,0) diagonal vs shift W_(0,1), centered Hermitian cosine/sine scores.
 N=100003;T=1e-3;q=1;s=2;C=7;M=2;e=2*sqrt(2*q*s)*C*C*M*T
 z=np.exp(2j*pi*np.arange(N)/N)
 bas=np.stack([sqrt(2)*z.real,-sqrt(2)*z.imag])
 # leading commutator acting on shift: iN(A(x)-A(x+1)) coefficient.
 Lc=1j*N*(bas-np.roll(bas,-1,axis=1));L=np.vstack([Lc.real.T,Lc.imag.T])/sqrt(N);Li=np.linalg.pinv(L)
 assert np.linalg.svd(L,compute_uv=False)[-1]>=4
 def Fd(a):
  A=a@bas
  V=(np.exp(1j*N*T*(A-np.roll(A,-1)))-1)/T
  return Li@np.concatenate([V.real,V.imag])/sqrt(N)
 for _ in range(30):
  a=rng.normal(size=2);b=rng.normal(size=2);a*=.5/np.linalg.norm(a);b*=.5/np.linalg.norm(b)
  r=np.linalg.norm(Fd(a)-Fd(b)-(a-b))/np.linalg.norm(a-b)
  assert r<=e*(1+1e-9);worst=max(worst,r/e);n+=1
 return n,mins,worst,N*T
if __name__=='__main__':
 print('exact group support/degree, sign patterns, retained moment words:',binary_fixtures())
 print('exact anchored complex-block (real coordinates) metric total/small/large and failure path tests:',metric_fixtures())
 print('physical probe numerical checks count, min singular, largest bound fraction, Nτ:',response_fixtures())
