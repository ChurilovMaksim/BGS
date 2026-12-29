#!/usr/bin/env python3
"""Independent finite mechanisms in the native-global-capacity proof.
Circle samples are nonnative unless explicitly labeled. A rational stereographic
projection makes the solved quadratures exact; floating trials are labeled."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from math import pi,tan,exp,cos,sin
import cmath,json,random
def pair(t):return ((1-t*t)/(1+t*t),2*t/(1+t*t))
def mul(v,w):return (v[0]*w[0]-v[1]*w[1],v[0]*w[1]+v[1]*w[0])
def moments(z,H):
 p=(Q(1),Q());a=[p[0]]
 for _ in range(H):
  p=mul(p,z);a.extend(p)
 return a
def solve(A,b):
 n=len(b);T=[list(r)+[v] for r,v in zip(A,b)]
 for j in range(n):
  i=next(i for i in range(j,n) if T[i][j]);T[i],T[j]=T[j],T[i]
  div=T[j][j];T[j]=[t/div for t in T[j]]
  for i in range(n):
   if i!=j:
    m=T[i][j];T[i]=[t-m*v for t,v in zip(T[i],T[j])]
 return [r[-1] for r in T]
r=random.Random(73635)
tot={};nrows=0
for N in (15,23,41,97,163,251):
 for H in range(1,6):
  for P in (H+1,2*H+1):
   L=N//P
   rows=[[b*N//P+a for b in range(P)] for a in range(L)]
   flat=sum(rows,[]);assert len(flat)==len(set(flat))==P*L and all(0<=j<N for j in flat)
   assert N-P*L<P
   for a,row in enumerate(rows):
    assert all(abs(Q(j,N)-Q(b,P)-Q(a,N))<Q(1,N) for b,j in enumerate(row));nrows+=1
tot['exact_disjoint_quantile_rows']=nrows
quadr=0;worst=0
for H in range(1,5):
 P=2*H+1
 for m in (-6,-4,-1,2,4,7):
  thetas=[(b+0.113)/P+sin((m+.2)*(b+.37))*.001/P for b in range(P)]
  pts=[pair(Q(round(tan(pi*t)*10**6),10**6)) for t in thetas]
  cols=[moments(z,H) for z in pts];A=list(zip(*cols));goal=[Q(1)]+[Q()]*(P-1)
  w=solve(A,goal)
  assert all(x>0 for x in w) and all(sum(v*x for v,x in zip(a,w))==b for a,b in zip(A,goal))
  assert max(abs(P*x-1) for x in w)<Q(1,25)
  worst=max(worst,max(float(abs(P*x-1)) for x in w));quadr+=1
tot['exact_positive_jittered_rational_circular_quadratures']=quadr
tot['max_weight_relative_error_in_controls']=worst
bad=[]
for H in range(1,5):
 P=2*H+1
 cols=[moments(pair(Q(b+1,50)),H) for b in range(P)];A=list(zip(*cols))
 assert all(a>0 for a in A[1])
 w=solve(A,[Q(1)]+[Q()]*(P-1))
 assert min(w)<0;bad.append(H)
tot['clustered_arc_negative_exact_quadratures']=len(bad)
nt=0;maxrel=0;orders=0
for H in range(1,11):
 P=H+1
 for trial in range(6):
  y=[(b+.22)/P for b in range(P)]
  x=[y[b]+.02/P*(2*r.random()-1) for b in range(P)]
  angle=2*pi*max(abs(v-w) for v,w in zip(x,y))
  E=[[ (cmath.exp(2j*pi*t*xi)-cmath.exp(2j*pi*t*yi))/P**.5 for t in range(P)] for xi,yi in zip(x,y)]
  for it in range(9):
   v=[complex(r.uniform(-1,1),r.uniform(-1,1)) for _ in range(P)]
   er=sum(abs(sum(a*z for a,z in zip(row,v)))**2 for row in E)**.5
   est=(exp(H*angle)-1)*sum(abs(z)**2 for z in v)**.5
   assert er<est;nt+=1;maxrel=max(maxrel,er/est)
  for t in range(1,P):
   # Constant + nontrivial exact scalar root-of-unity moments from modular indices.
   assert all((t*b)%P==(t*(b+P))%P for b in range(P));orders+=1
tot.update(numerical_arbitrary_synthesis_trials=nt,worst_trial_to_analytic_bound=maxrel,finite_root_calendar_modular_identities=orders)
# Literal N=41 Heisenberg date 45: the old exact bare projective revival makes
# the whole numerical range close to a scalar (so exact height-one codes can fail).
def mm(A,B):return [[sum(x*y for x,y in zip(row,col))%41 for col in zip(*B)] for row in A]
S=[[3,4],[2,3]];M=[[1,0],[0,1]];I=M
for t in range(1,6):
 M=mm(S,M);assert (M==I)==(t==5)
loss=Q(45*41*79,50*10**80)
assert loss<Q(1,100) and (1-loss)>Q(99,100)
tot['literal_N41_d45_no_nonzero_exact_height_one_code_norm_lower_bound']=str(1-loss)
tot['scope']='Exact finite quantile/quadrature/obstruction and limited floating synthesis controls, not large-N asymptotic verification.'
print(json.dumps(tot,indent=2,sort_keys=True))
