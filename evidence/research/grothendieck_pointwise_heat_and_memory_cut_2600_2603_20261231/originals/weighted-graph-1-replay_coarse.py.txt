import itertools as it, math
from fractions import Fraction as F
import numpy as np
import sympy as sp
# Exact rational coarse-support Möbius / connected-partition recursion versus complete fine graph enumeration.
D=4; cells=[0,0,1,2]; Cset=set(cells); A=F(3,5); C=F(7,10); T=C/A; Mx=4
K=[[F((i+2*j+1)%5-2,11) for j in range(D)] for i in range(D)]
zero=lambda:[F(0)]*(Mx+1)
def add(a,b):return [x+y for x,y in zip(a,b)]
def mul(a,b):return [sum(a[j]*b[i-j] for j in range(i+1)) for i in range(Mx+1)]
def parts(s):
 if not s:yield [];return
 x=min(s)
 for p in parts(s-{x}):
  yield [{x}]+p
  for i in range(len(p)): yield p[:i]+[p[i]|{x}]+p[i+1:]
def ratio(S):
 inds=[i for i in range(D) if cells[i] in S];n=len(inds)
 if not n:return [F(1)]+[F(0)]*Mx
 Q=sp.Matrix([[sp.Rational(K[i][j].numerator,K[i][j].denominator) for j in inds] for i in inds]);
 ls=[F(0)]+[F((Q**d).trace())*(A**d-C**d)/d for d in range(1,Mx+1)]
 out=[F(1)]
 for m in range(1,Mx+1):out.append(sum(d*ls[d]*out[m-d] for d in range(1,m+1))/m)
 return out
sets=[frozenset(x) for k in range(4) for x in it.combinations(Cset,k)]; ratios={s:ratio(s) for s in sets};B={};G={};direct={s:zero() for s in sets if s}
for s in sets:
 if not s:continue
 G[s]=[sum((-1)**(len(s)-len(t))*ratios[t][i] for t in sets if t<=s) for i in range(Mx+1)]
 B[s]=G[s][:]
 for p in parts(set(s)):
  if len(p)<2:continue
  q=[F(1)]+[F(0)]*Mx
  for t in p:q=mul(q,B[frozenset(t)])
  B[s]=add(B[s],[-x for x in q])
graphs=0
for m in range(1,Mx+1):
 for edges in it.combinations_with_replacement(range(D*D),m):
  M=[[0]*D for _ in range(D)]
  for idx in edges:i,j=divmod(idx,D);M[i][j]+=1
  n=list(map(sum,M)); cols=[sum(row[j] for row in M) for j in range(D)]
  if n!=cols:continue
  V=[i for i in range(D) if n[i]];S=frozenset(cells[i] for i in V)
  ed={(cells[i],cells[j]) for i in V for j in V if M[i][j] or M[j][i]};seen={min(S)}
  for _ in S:seen|={j for i,j in ed if i in seen}
  if seen!=set(S):continue
  P=sp.Matrix([[sp.Rational(M[i][j],n[i]) for j in V] for i in V]);det=F((sp.eye(len(V))-sp.Rational(T.numerator,T.denominator)*P).det());c=F(math.prod(math.factorial(x) for x in n),math.prod(math.factorial(x) for row in M for x in row));prod=math.prod(K[i][j]**M[i][j] for i in V for j in V)
  direct[S][m]+=A**m*c*det*prod;graphs+=1
assert B==direct,(B,direct)
# Actual discrete periodized Gaussian Weyl aperture numerical gap for finite Planck cells.
cases=0;worst=0.
for N in [41,81,161]:
 n=np.arange(N);dist=(n+N/2)%N-N/2;g=np.exp(-np.pi*dist**2/N);g/=np.linalg.norm(g);L=math.ceil(math.sqrt(N));
 def aperture(cset):
  E=np.zeros((N,N),complex)
  for aa,bb in cset:
   for a in range(aa*L,min((aa+1)*L,N)):
    for b in range(bb*L,min((bb+1)*L,N)):
     v=np.roll(g,a)*np.exp(2j*np.pi*b*n/N);E+=np.outer(v,v.conj())/N
  return E
 for cset in [[(0,0)],[(0,0),(1,0)],[(0,0),(2,2)],[(0,0),(1,1),(2,0)]]:
  norm=np.linalg.eigvalsh(aperture(cset))[-1];assert norm<1-1e-8;cases+=1;worst=max(worst,norm)
print('PASS',graphs,'connected fine graph terms /',len(B),'exact coarse support identities,',cases,'finite coherent aperture gap controls; max norm',worst)
