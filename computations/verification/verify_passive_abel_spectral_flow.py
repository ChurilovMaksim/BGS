#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if not __debug__ or sys.flags.optimize:raise SystemExit('requires assertions')
import math, json, itertools as it
from collections import Counter
import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq
C=Counter();rng=np.random.default_rng(535408)
def ck(x,k):
 if not x:raise AssertionError(k)
 C[k]+=1
# The drive is physically ordered and generally noncommutative, not constructed
# by prescribing nodes; use an actual matrix-space resolvent as independent oracle.
for n in (3,4,5):
 F=np.exp(2j*np.pi*np.arange(n)[:,None]*np.arange(n)/n)/np.sqrt(n);P=np.roll(np.eye(n),1,axis=0);A=rng.integers(-2,3,(n,n))+1j*rng.integers(-2,3,(n,n));A=(A+A.conj().T)/8;B=np.diag(np.sqrt(np.arange(1,n+1)))
 for t in (0.,.37,-.61,1.1):
  U=expm(1j*t*A)@F@expm(1j*t*B)@P; G=np.kron(U,U.conj());rot=np.exp(1j*(.37+t/7))*U.conj().T
  for D,b in ((1,1),(3,2),(4,7),(n,n+1)):
   for s in (.77,1.52):
    z=np.exp(-s);M=np.linalg.matrix_power(G,D);L=np.linalg.matrix_power(G,b);passive=np.trace(np.linalg.solve(np.eye(n*n)-z*M,L)); dates=[b+D*j for j in range(72)];series=sum(z**j*abs(np.trace(np.linalg.matrix_power(U,h)))**2 for j,h in enumerate(dates));xr=np.linalg.eigvals(rot);g=xr[:,None]/xr;other=(g**b/(1-z*g**D)).sum();ck(abs(passive-series)<1e-10 and abs(passive-other)<1e-10 and abs(passive.imag)<1e-10,'noncommuting physical matrix-space resolvent equals direct sparse intensity train and reflected-flow rational datum')
    J=n*(n-1)+1;finite=sum(z**j*abs(np.trace(np.linalg.matrix_power(U,b+D*j)))**2 for j in range(2*J));nodelist=np.linalg.eigvals(U);yy=nodelist[:,None]/nodelist;form=(yy**b*(1-(z*yy**D)**(2*J))/(1-z*yy**D)).sum();ck(abs(finite-form)<1e-10,'truncated positive 2J-date encoding from the ordinary finite family')
# Formal B3 edge argument, exact integer support, no root recovery by numerical rational fit.
for n in range(3,10):
 E=[(i,j) for i in range(n) for j in range(n) if i!=j];unit=np.eye(n,dtype=int);formal={tuple(unit[i]-unit[j]):(i,j) for i,j in E};edges={e:set() for e in E}
 for (i,j),(k,l) in it.combinations(E,2):
  isedge=tuple(unit[i]-unit[j]-unit[k]+unit[l]) in formal;ck(isedge==(i==k or j==l),'two directed formal gaps can be followed by a third exactly for common numerator or denominator')
  if isedge:edges[(i,j)].add((k,l));edges[(k,l)].add((i,j))
 # Bron-Kerbosch maximal clique enumeration of the pair-compatibility graph.
 def maximal(R,P,X):
  if not P and not X:yield frozenset(R);return
  pivot=max(P|X,key=lambda t:len(P&edges[t]));
  for v in list(P-edges[pivot]):
   yield from maximal(R|{v},P&edges[v],X&edges[v]);P.remove(v);X.add(v)
 cl=set(maximal(set(),set(E),set()));wanted={frozenset((i,j) for j in range(n) if j!=i) for i in range(n)}|{frozenset((j,i) for j in range(n) if j!=i) for i in range(n)};ck(cl==wanted,'all maximal cliques are the full projective row/column alternatives')
 for D,b in ((2,3),(5,7),(11,4),(2*n+1,2*n)):
  x=next(x for x in range(-b,b+1) if (1-D*x)%b==0);y=(1-D*x)//b
  for v in formal:ck(all(x*(D*q)+y*(b*q)==q for q in v),'shared-pole coprime powers recombine without losing gap labels')
# IFT instability: real-analytic equal-value curve through a concrete target, then
# static rational Hamiltonian approximants. Check separation from every projective orbit.
for D,b in ((2,3),(3,5),(5,2)):
 z=np.exp(-.91);phi=np.array([0.,.91,2.77,3.98]);g=lambda q: abs(0j)+(lambda d:(d**b/(1-z*d**D)).sum().real)(np.exp(1j*(q[:,None]-q[None,:])));target=g(phi)
 for delta in (.00055,-.00095,.0011):
  y=phi.copy();y[1]+=delta;fixed=lambda t:g(np.array([y[0],y[1],t,y[3]]))-target
  # Choose nearest sign bracket from the entire anchored interval.
  xx=np.linspace(phi[2]-.1,phi[2]+.1,221);brackets=[(a,b0) for a,b0 in zip(xx,xx[1:]) if fixed(a)*fixed(b0)<=0];lo,hi=min(brackets,key=lambda u:abs((u[0]+u[1])/2-phi[2]));y[2]=brentq(fixed,lo,hi,xtol=5e-14)
  for dig in (5,8,11):
   q=np.round(y,dig);dist=min(max(abs(np.exp(1j*(q-q[0]))-np.exp(1j*s*(v-v[0])))) for perm in it.permutations(phi) for v in (np.array(perm),) for s in (-1,1));ck(dist>abs(delta)*.64 and abs(g(q)-target)<600*10.**(-dig),'arithmetic diagonal competitors stay projectively separated despite converging passive datum')
# A frequency-tagged attenuation cannot separate coefficients if it is allowed
# to equal a known coefficient-field quantity; coprimality also matters.
for s in (2,3,7):
 for j in range(1,9):
  coeff={(0,j):1,(1,j-s):-1};img=Counter()
  for (h,b),v in coeff.items():img[b+h*s]+=v
  ck(not any(img.values()),'a purely phase-tagged instead of real damping would mix algebraic frequencies')
print(json.dumps({'scope':'Finite algebra and continuity controls only; no empirical transcendence or reconstructibility claim.','counts':dict(C)},sort_keys=True,indent=2))
