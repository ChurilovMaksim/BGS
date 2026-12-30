#!/usr/bin/env python3
"""Independent exact affine-return, radical, threshold and full-primitive audit."""
from fractions import Fraction as Q
from collections import Counter
import json,itertools,hashlib
counts=Counter()
def ck(v,k):
 if not v: raise ArithmeticError(k)
 counts[k]+=1
L=(3,-4,-2,3); E=(1,0,0,1)
def mm(X,Y): a,b,c,d=X;e,f,g,h=Y;return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def mv(X,v): a,b,c,d=X;x,y=v;return a*x+b*y,c*x+d*y
def scale(k,x):return tuple(k*a for a in x)
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def dp(x,y):return x[0]*y[1]-x[1]*y[0]
def powr(m):
 D=E
 for _ in range(m):D=mm(D,L)
 return D
def inv(X): a,b,c,d=X;det=a*d-b*c;return tuple(Q(u,det) for u in (d,-b,-c,a))
def integer(x): return Q(x).denominator==1
def tw(x):return max(Q(),4-16*abs(x-Q(3,2)))**2
for d,k in itertools.product(range(1,8),[1,2,3,5,8,11]):
 m=d*k
 Ld=powr(d);M=powr(m);D=sub(Ld,E);B=sub(M,E)
 for u,v in itertools.product([(1,0),(0,1),(3,-5),(-1,4)],repeat=2):
  X=mv(inv(D),u);Y=mv(inv(D),v)
  ck(integer(dp(mv(B,X),Y)-k*dp(mv(D,X),Y)),'restricted_polarization_mod_one')
  for N in [3,5,9,13,41,1681]:
   a=v;z=scale(Q(1,N),mv(inv(sub(E,M)),a))
   ck(scale(N,mv(sub(E,M),z))==a,'plane_shift_solves_two_sided_conjugation')
   u1=N*dp(mv(B,X),z)
   ck(u1==dp(X,mv(inv(M),a)),'exact_unreduced_affine_plane_character')
   ck(integer(u1-dp(X,a)),'reduced_affine_character_invariant_under_full_clock')
   for w in ((1,0),(0,1)):
    ck(integer(N*(dp(mv(M,w),z)-dp(w,z))),'shift_preserves_return_character')
def ps(j):return j*(j+1)*(2*j+1)//6
for N in list(range(5,350,4))+[41**n for n in range(1,33)]:
 a=(N-1)//4
 wsum=Q(32*ps(a)-8*a*(a+1)+2*a,1)*16/N**2
 msum=Q(3*N,2)*wsum/N**2
 ck(msum==4-Q(16*N-12,N**3),'exact_tent_center_first_moment')
 ck(wsum<3*N,'exact_tent_weight_budget')
 if N<350:
  pairs=[m for m in range(2*N+1) if tw(Q(m,N))]
  ck(sum(tw(Q(m,N)) for m in pairs)==wsum and 2*sum(m*tw(Q(m,N)) for m in pairs)==3*N*wsum,'exhaustive_tent_pair_count_both_halves')
a=Q(43,100); inv_approx=Q(651,1000)
ck(1+a+a*a/2+a**3/6+a**4/24>1/inv_approx,'exponential_directed_bound')
for m,tol,squared_tol in [(52,Q(5,10**5),Q(1,10**16)),(2101,Q(1,10**30),Q(1,10**30))]:
 ck(Q(8,5)*m**3*inv_approx**m<tol and 2*m*inv_approx**(2*m)<squared_tol,'fully_rational_exponential_threshold')
 ck(inv_approx*(m+1)**3<m**3,'discrete_envelope_decreasing')
piu=Q(22,7);weights=sum(tw(Q(5*k,41)) for k in (11,12,13,14))
ck(weights==Q(35648,1681),'four_resonance_weights');ck(weights*(1-Q(28,10000)*piu)**2-4-Q(1,1000)>Q(1683,100),'directed_signed_threshold')
for n in range(25,30):
 N=41**n
 for l,v in [(False,Q(2174014104481369,10**14)),(True,Q(2174014104481374,10**14))]:
  h=v-4+Q(16*N-12,N**3)+(Q(1,10**18) if l else -Q(1,10**18))
  ck(h<Q(1774014104481375,10**14) if l else Q(1774014104481368,10**14)<h,'propagate_two_sided_actual_interval')
print(json.dumps({'counts':dict(sorted(counts.items())),'total':sum(counts.values()),'source':'c55e864cb613119853978ec318f20ee713098cce37d24e3bb4e489bc91bc3390','scope':'independent finite affine return and literal rational tests, not asymptotic evidence'},sort_keys=True,indent=2))
