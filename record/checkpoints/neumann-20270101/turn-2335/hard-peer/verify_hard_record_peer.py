"""Independent exact Boolean/tube/character tests for 5401763a, not a proof of native FUP."""
from collections import Counter,deque
from itertools import product,combinations
from fractions import Fraction as F
import hashlib,json,math
from pathlib import Path
import numpy as np
from sympy import Matrix
root=Path(__file__).resolve().parents[2]
src=root/'neumann_20270101/native_noncommon/hard/native_hard_long_dwell_record_total_variation_and_bulk_noncommon.md'
H='5401763a310ead154267e305e9db1506767e1ff62a623d4295f67a3106c5249c'
if hashlib.sha256(src.read_bytes()).hexdigest()!=H:raise RuntimeError('wrong source')
C=Counter()
def ck(key,p):
    if not p:raise ArithmeticError(key)
    C[key]+=1
def subsets(s):
    t=tuple(s)
    for k in range(len(t)+1):
        for v in combinations(t,k):yield frozenset(v)
def run(w,u):
    n=len(w);out=[];occ=set()
    if all(w):return frozenset()
    for i in range(n):
        if w[i] and not w[i-1]:
            j=1
            while w[(i+j)%n]:j+=1
            if j>=u:out.append((i,j))
    return frozenset(out)
for m in range(3,12):
  for u in (1,2,3):
    allw=list(product((0,1),repeat=m))
    records=set(run(w,u) for w in allw)
    for w in allw:
        s=run(w,u);D=sum(j for i,j in s)
        occupied=[(i+t)%m for i,j in s for t in range(j)]
        ck('exact_no_overlapping_maximal_runs',len(set(occupied))==D and (not s or D+len(s)<=m))
        for i,j in s:ck('actual_run_boundary',not w[i-1] and not w[(i+j)%m] and all(w[(i+t)%m] for t in range(j)))
    for T in (1,max(2,m//2),m):
       def val(s):
          if s not in records or sum(j for i,j in s)<T:return 0j
          b=sum((i+1)*(j+1) for i,j in s)+len(s)**2
          return 1j**(b%4)
       sub=set()
       for s in records:sub.update(subsets(s))
       cof={s:sum(((-1)**(len(s)-len(t)))*val(t) for t in subsets(s)) for s in sub}
       for s,c in cof.items():
           ck('mobius_support_of_nonzero_term',abs(c)<1e-14 or sum(j for i,j in s)>=T)
           ck('bounded_boolean_coefficient',abs(c)<=2**len(s))
       for s in records:ck('arbitrary_labeled_record_exact',sum(cof[t] for t in subsets(s))==val(s))
# Native bare visit of length l equals point in one exact thin surd rectangle, incl closed boundaries.
def mul(u,v):return (u[0]*v[0]+2*u[1]*v[1],u[1]*v[0]+u[0]*v[1])
def sg(u):
    a,b=u
    if a==0:return (b>0)-(b<0)
    if b==0:return (a>0)-(a<0)
    if a*b>0:return (a>0)-(a<0)
    return ((a>0)-(a<0))*((a*a>2*b*b)-(a*a<2*b*b))
def inside(u,bnd):return sg((u[0]-bnd,u[1]))<=0 and sg((u[0]+bnd,u[1]))>=0
A=Matrix([[3,-4],[-2,3]])
for m in (1,2,3,4,5):
   G=A**m-Matrix.eye(2);M=abs(int(G.det()));ad=G.adjugate();gens=[tuple(int(z)%M for z in ad[:,j]) for j in (0,1)]
   pts={(0,0)};qq=deque(pts)
   while qq:
      x=qq.popleft()
      for a in gens:
          v=((x[0]+a[0])%M,(x[1]+a[1])%M)
          if v not in pts:pts.add(v);qq.append(v)
   ck('native_root_grid_order',len(pts)==M)
   L=lambda z:((3*z[0]-4*z[1])%M,(-2*z[0]+3*z[1])%M)
   for center in ((0,0),(M//2,M//2)):
      def su(z):
          a,b=((z[i]-center[i])%M for i in range(2))
          a=a-M if 2*a>M else a;b=b-M if 2*b>M else b
          return (2*b,a),(-2*b,a)
      # Stable, unstable absolute coordinate radii 1/30 and 1/34, respectively.
      v={z:su(z) for z in pts};inn={z:inside(mul(v[z][0],(30,0)),4*M) and inside(mul(v[z][1],(34,0)),4*M) for z in pts}
      for z in pts:
          walk=z;powL=(1,0);status=True
          for j in range(1,m+1):
              status=status and inn[walk]
              form=inside(mul(v[z][0],(30,0)),4*M) and inside(mul(mul(v[z][1],(34,0)),powL),4*M)
              ck('true_conjugated_thin_rectangle',form==status)
              powL=mul(powL,(3,2));walk=L(walk)
          ck('all_one_only_protected_root',not status or z==center)
# Irrational halfplane sign control: choose a strict rational separator preserving all grid labels; normalized DFT finite norm.
for M in (9,17,31,49):
    x,y=np.indices((M,M));raw=(np.sqrt(2)*x-y+.173>=0);found=False
    for d in (100,1000,10000,100000):
       aa=round(np.sqrt(2)*d);dd=round(.173*d)
       a=aa*x-d*y+dd;z=a>=0
       if np.array_equal(z,raw):
          found=True
          lim=2*max(abs(a.min()),abs(a.max()))+2;mod=2*lim+1
          ck('cyclic_halfplane_no_alias',np.array_equal((a%mod)<=lim,z))
          break
    ck('true_incl_excl_irrational_labels',found)
    aw=lambda t:np.abs(np.fft.fft2(t)/M**2).sum()
    ck('offgrid_single_coordinate_chirp_A',aw(np.exp(2j*np.pi*(.113*x+.077*y)))<=4*(1+math.log(M))**2)
# Essential negative for raw-root TV vs pushforward variation: one record with large root phases cancelling exactly.
rootph=np.array([1,-1,1j,-1j]*16);ck('pushforward_not_full_absolute',abs(rootph.sum())==0 and np.abs(rootph).sum()==64)
# Same-geometric scalar cancellation and sparse torsion perturbation estimate for unstructured complex marks.
for n in (12,18,24,30,36):
    z=np.exp(2j*np.pi*np.arange(n)**2/n)/n
    z2=z.copy();z2[::5]*=1j
    for d in (2,3,6):
        K=tuple(range(0,n,n//d));err=sum(abs(z2[i]*np.conj(z2[(i+t)%n])-z[i]*np.conj(z[(i+t)%n])) for i in range(n) for t in K)
        ck('small_fiber_radical_tv',err<=2*d*np.abs(z2-z).sum()/n+1e-12)
print(json.dumps({'pinned':H,'controls':dict(sorted(C.items())),'total':sum(C.values()),'scope':'independent discrete geometry, Boolean transform, finite Fourier and signed-variation checks; analytic proof in peer receipt'},sort_keys=True))
