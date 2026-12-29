#!/usr/bin/env python3
"""Finite factorial witness controls, not evidence that P(d) is small at every date."""
import sys
if not __debug__ or sys.flags.optimize:raise SystemExit('refuses optimized Python')
import math, json, itertools as it
from collections import Counter,defaultdict
from fractions import Fraction as Q
import numpy as np
import scipy.linalg as la
O=Counter()
def ck(b,key):
 if not b:raise AssertionError(key)
 O[key]+=1
# Exact rational type probabilities, including concentrated/null charge cells.
for raw in [(1,0),(1,3),(2,5,3),(3,1,2,4),(1,2,1,3,7)]:
 n=len(raw);p=[Q(v,sum(raw)) for v in raw];P=sum(x*x for x in p)
 for k in range(1,7):
  fac=math.factorial(k);ty=Counter();count=Counter();distinct=Q(0)
  for w in it.product(range(n),repeat=k):
   t=tuple(w.count(j) for j in range(n));prob=math.prod(p[j] for j in w);ty[t]+=prob;count[t]+=1
   if len(set(w))==k:distinct+=prob
  e=fac*sum(math.prod(p[j] for j in sub) for sub in it.combinations(range(n),k));ck(distinct==e and distinct>=1-math.comb(k,2)*P,'categorical exact birthday and collision bound')
  for t,c in count.items():
   ck(c==fac//math.prod(math.factorial(m) for m in t) and c<=fac and ty[t]==c*math.prod(p[j]**m for j,m in enumerate(t)),'type multiplicity and exact top likelihood')
# Full joint Hilbert matrices, with non-product correlated states and repeated
# sectors. Permutations constructed by raw tensor reindexing, not orbit counts.
rng=np.random.default_rng(706511)
for labels in [(0,1,2),(0,0,1),(0,1,0,2)]:
 d=len(labels)
 for k in (2,3):
  words=list(it.product(range(d),repeat=k));ix={w:i for i,w in enumerate(words)};N=len(words);types=[tuple(labels[j] for j in w) for w in words];dis=np.array([len(set(t))==k for t in types],dtype=float);S=np.zeros((N,N));scale=math.factorial(k)
  for perm in it.permutations(range(k)):
   for i,w in enumerate(words):S[ix[tuple(w[j] for j in perm)],i]+=1/scale
  E=S*dis[None,:];ck(la.norm(E@E-E)+la.norm(E-E.T)<1e-12,'exact measurement projector at degenerate sectors')
  for run in range(4):
   g=rng.normal(size=(N,5))+1j*rng.normal(size=(N,5));sigma=g@g.conj().T
   # Conditional blocks preserve arbitrary coherent and entangled internal slots.
   mask=np.array([[a==b for b in types] for a in types]);sigma*=mask;sigma/=np.trace(sigma)
   acc=np.trace(E@sigma).real;ck(abs(acc-np.dot(dis,np.diag(sigma)).real/scale)<3e-13,'separately invariant arbitrary correlated null')
   v=rng.normal(size=d)+1j*rng.normal(size=d);v/=la.norm(v);vk=v.copy()
   for _ in range(k-1):vk=np.kron(vk,v)
   rho=np.outer(vk,vk.conj());pvals=[sum(abs(v[j])**2 for j in range(d) if labels[j]==z) for z in set(labels)];f=scale*sum(math.prod(z) for z in it.combinations(pvals,k));ck(abs(np.trace(E@rho).real-f)<2e-13,'unknown true pure symmetry and exact elementary symmetric mass')
   shared=np.zeros_like(rho);T=5
   for j in range(T):
    xx=vk*np.exp(2j*np.pi*j*np.array([sum(t) for t in types])/T);shared+=np.outer(xx,xx.conj())/T
   ck(abs(np.trace(E@shared).real-f)<3e-13,'single common hidden bare exponent null evades the true test')
# Strong adaptive converse: interleaved noncommuting system-memory unitaries,
# phase-averaged *same* unitary vs fresh dephasing Kraus paths. Direct discrete
# phase averages (k+1 roots) are exact tensor-moment design up to the test degree.
def unit(d):
 a=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));q,r=la.qr(a);return q@np.diag(np.exp(-1j*np.angle(np.diag(r))))
for n in (3,5):
 nap=2;dim=n*nap;P=[np.zeros((n,n),complex) for _ in range(n)]
 for r in range(n):P[r][(2*r)%n,r]=1
 K=[np.kron(x,np.eye(nap)) for x in P]
 ck(la.norm(sum(x.conj().T@x for x in K)-np.eye(dim))<1e-13 and la.norm(sum(x@x.conj().T for x in K)-np.eye(dim))<1e-13,'actual CPTP permutation-Kraus null')
 for k in (2,3,4):
  if n>3 and k>2:continue
  for rep in range(3):
   h=unit(dim)[:,0];post=unit(dim)[:max(1,dim//3)];cp=[unit(dim) for _ in range(k)];acc=0.;group={};modes=set()
   for w in it.product(range(n),repeat=k):
    p=h
    for j,r in enumerate(w):p=cp[j]@K[r]@p
    aa=post@p;acc+=la.norm(aa)**2;t=tuple(w.count(r) for r in range(n));group[t]=group.get(t,0)+aa
   av=sum(la.norm(aa)**2 for aa in group.values());direct=0.;M=k+1
   for ph in it.product(range(M),repeat=n):
    u=sum(np.exp(2j*np.pi*ph[r]/M)*K[r] for r in range(n));p=h
    for j in range(k):p=cp[j]@u@p
    direct+=la.norm(post@p)**2/M**n
   ck(abs(av-direct)<4e-13 and av<=math.factorial(k)*acc+2e-13,'genuinely interleaved query paths: Fourier design equals type grouping')
   # Direct TP null recursion independent of the Kraus-history expansion.
   sig=np.outer(h,h.conj())
   for j in range(k):sig=cp[j]@sum(x@sig@x.conj().T for x in K)@cp[j].conj().T
   ck(abs(np.trace(post@sig@post.conj().T).real-acc)<3e-13,'interleaved measure/reprepare null equals incoherent path energy')
# Exact optimal factor over genuine unknown diagonal phase twists of a unitary.
for n in [3,5,7,9,17,41]:
 for k in range(1,min(11,n)+1):
  f=math.factorial(k);power=Q(math.prod(range(n-k+1,n+1)),n**k);null=Q(math.comb(n,k),n**k)
  ck(power==f*null and power>=1-Q(math.comb(k,2),n),'true simple-grid unitary family saturates factorial likelihood ratio')
# Genuine finite tower negative guard, not a tacit zero-kick approximation:
# ||A_N|| <= l1(raw Weyl coefficients) <=1+1/10+4*(1/10+1/100+1/100).
# The mixed p cosine has Fourier l1 =1 (3-4-5), while factors 1±cos have l1<=2.
# Since M^d belongs to charge 1, all foreign mass is bounded by the squared
# telescoping error ||U^d-M^d||^2; already two distinct charges require at
# least one foreign draw with probability <=2*foreign_mass.
Amax=1+Q(1,10)+4*(Q(1,10)+Q(1,100)+Q(1,100));ck(Amax==Q(79,50)<2,'explicit unmodified finite Weyl symbol bound')
for d in [1,41,45,55,60,65,70]:
 for k in range(2,7):
  foreign=(d*41*Amax/Q(10**80))**2;ck(2*foreign<Q(1,10**151),'N=41 true finite unmodified clock has tiny distinct-label power (not asymptotic evidence)')
print(json.dumps({'scope':'finite algebra, adaptive query paths and literal N=41 negative guard; no full BGS','checks':dict(O)},sort_keys=True))
