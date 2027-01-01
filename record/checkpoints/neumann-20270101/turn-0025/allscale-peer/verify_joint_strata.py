"""Independent exact/deterministic stress for the all-r d2cb7525 heavy-cell proof."""
from fractions import Fraction as Q
from collections import Counter,deque
from itertools import product,combinations
from math import gcd,lcm,pi
import numpy as np,hashlib,json
from pathlib import Path
D=Path(__file__).resolve().parents[2]/'neumann_20270101/native_noncommon/hard/native_all_scale_macroscopic_overbooking_by_joint_template_arrangements.md'
C=Counter()
def ck(k,x,n=1):
 if not x:raise ArithmeticError(k)
 C[k]+=n
ck('source',hashlib.sha256(D.read_bytes()).hexdigest()=='d2cb7525e62d4b8d4718e9555f7bbbbb80dbd60cb5e934795805d581396586d0')
for d in range(1,111):
 for e in range(1,111):
  adj=[[] for i in range(d+e)]
  for t in range(d+e):adj[t%d].append(d+t%e);adj[d+t%e].append(t%d)
  seen=set();g=gcd(d,e)
  for i in range(d):
   if i in seen:continue
   qu=deque([i]);seen.add(i);classes={i%g};cnt=0
   while qu:
    j=qu.popleft();cnt+=1;classes.add((j if j<d else j-d)%g)
    for k in adj[j]:
     if k not in seen:qu.append(k);seen.add(k)
   ck('complete_observed_residue_graph',cnt==(d+e)//g and len(classes)==1)
# Tensorized sparse-heavy interpolation for arbitrary record weights with incompatible substate extension.
hyp=[tuple(sorted(set(t))) for n in range(4) for t in combinations(range(3),n)];cores=[(),(0,),(1,),(2,)];H=lambda v:0 if sum(map(len,v))==0 else (sum((i+1)*(7+sum((x+1)**2 for x in t))**3 for i,t in enumerate(v))%79)-35
for record in product(hyp, repeat=3):
 def cof(R):
  c=Counter({():1});
  for x in R:c[(x,)]+=1;c[()]-=1
  if len(R)>=2:
   # Difference implements evaluation at whole R, not “one arbitrarily chosen heavy flag”.
   c[R]+=1;c[()]-=1
   for x in R:c[(x,)]-=1;c[()]+=1
  return c
 cs=[cof(R) for R in record];s=sum(H(v)*cs[0][v[0]]*cs[1][v[1]]*cs[2][v[2]] for v in product(*[list(c) for c in cs]));ck('three_cell_complete_difference',s==H(record))
# Actual 4D finite grid tests: not a group hom from centered integers to arbitrary scalar modulus.
# Direct normalized discrete Fourier arrays and shifted off-grid factors on the translated coset.
for q in (4,5,6,7,9):
 ns=np.stack(np.meshgrid(*([np.arange(q)]*4),indexing='ij'),axis=-1);ns=(ns+q//2)%q-q//2
 for P in ([1,-3,2,5],[0,-4,8,-2],[7,4,0,9]):
  p=np.array(P);Z=ns@p; M=4*(1+int(np.max(np.abs(Z))));z=np.arange(M);zc=(z+M//2)%M-M//2
  for eta,t in ((0,-3),(1,0),(0,4)):
   f=(Z<(t+eta)).astype(int);one=(zc<(t+eta));hat=np.fft.fft(one)/M
   allcos=np.array([[np.exp(2j*pi*h*a*np.arange(q)/M) for a in range(1)] for h in range(1)])
   for iv in ((0,0,0,0),(q-1,2,1,0),(q//2,q//2,q//2,q//2)):
    got=0j
    for h in range(M):got+=hat[h]*np.prod(np.exp(2j*pi*h*p*ns[iv]/M))
    ck('true_affine_fourier_halfspace',abs(got-f[iv])<1e-10)
   norm=float(np.abs(np.fft.fftn(f)).sum()/q**4);ck('four_dimensional_wiener_polynomial_log_bound',norm<(2+np.log(M))*(2+np.log(q))**4)
   omitted=[n[0] for n in ns.reshape(-1,4) if n[0]==-q//2];C['half_open_actual_grid_corners']+=len(omitted)
# Actual hyperbolic lift test with rational denominator, arbitrary affine coset and d-date Bowen separation.
L=(3,-4,-2,3);I=(1,0,0,1)
def mul(A,B):return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def act(A,x):return (A[0]*x[0]+A[1]*x[1],A[2]*x[0]+A[3]*x[1])
def sub(x,y):return (x[0]-y[0],x[1]-y[1])
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def red(x):return tuple(t%1 for t in x)
def cen(x):return tuple((t+Q(1,2))%1-Q(1,2) for t in x)
P=[I]
for j in range(32):P.append(mul(P[-1],L))
def root(d,u):a,b,c,e=P[d];a-=1;e-=1;z=a*e-b*c;return (Q(e*u[0]-b*u[1],z),Q(a*u[1]-c*u[0],z))
for d in range(1,10):
 k=(Q(3,41),Q(2,41));R=[]
 for n in product(range(-6,7),repeat=2):
  z=red(root(d,sub(n,k)));R.append(z);ck('true_affine_coset_not_falsely_periodic',red(sub(act(P[d],z),z))==red(tuple(-t for t in k)))
 for z in sorted(set(R))[:16]:
  for w in sorted(set(R))[-16:]:
   if z!=w:ck('affine_coset_d_bowen_separated',any(max(map(abs,cen(act(P[j],sub(z,w)))))>=Q(1,20) for j in range(d)))
for m in range(3,100):
 for d in range(1,m//2+1):
  for s in (1,max(1,m//8),m//2,m-1):ck('gain_at_least_half_s',2*min(m,s+d)>=2*d+s)
print(json.dumps({'checks':sum(C.values()),'counters':dict(sorted(C.items()))},sort_keys=True,indent=2))
