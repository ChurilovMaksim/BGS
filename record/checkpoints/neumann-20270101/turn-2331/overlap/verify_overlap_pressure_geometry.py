"""Finite compression of f84/de86. Exact true geometry is separated from synthetic pressure calculations."""
from pathlib import Path
from collections import Counter, deque
from itertools import product
from fractions import Fraction as F
import hashlib, json, math
from sympy import Matrix, Rational as R
C=Counter()
def ck(key,p):
    if not p:raise ArithmeticError(key)
    C[key]+=1
base=Path(__file__).resolve().parent
pins={'longest_common_physical_track_and_rectangle_cost.md':'f84c9b900d17a294d370c7f5963a186d1fe8b647e7d8f91824a63b0ef92f2556','optimal_native_separated_rectangle_mass.md':'de86f4dbe290bb74da540729718b8942d897ced7b2716e78df1382e1994ad3e6','TRACE1888_prior_scope_receipt.md':'2c638d67ee39757e17e92d3e9413a0333a33d2096c9a293a9749019fb279a09c'}
for f,h in pins.items():
    if hashlib.sha256((base/f).read_bytes()).hexdigest()!=h:raise RuntimeError('source pin '+f)
runtime=base.parents[1]/'relay-audit/source727/mathematics/fixed-map'
rhs='native_conditional_phase_and_sharp_shadow_front.md'
if hashlib.sha256((runtime/rhs).read_bytes()).hexdigest()!='e741de723f288905a423b9a0575524e06e5018b9b5881cf6044d144f415b2119':raise RuntimeError('prior source changed')
# Actual torus simple geometry: FM001 (6) ||h_κ-id||≤8400 |κ|, κ=10^-80/(2π), so any
# sup-metric distance to threshold with >2*8400e-80 absolute margin is the same on true orbits.
A=Matrix([[3,-4],[-2,3]])
summ=[]
for m in (1,2,3,4):
    H=A**m-Matrix.eye(2);D=abs(int(H.det()));B=H.adjugate();gens=[tuple(int(z)%D for z in B[:,i]) for i in range(2)]
    todo=deque([(0,0)]);G={(0,0)}
    while todo:
        z=todo.popleft()
        for w in gens:
            v=((z[0]+w[0])%D,(z[1]+w[1])%D)
            if v not in G:G.add(v);todo.append(v)
    ck('true_root_count',len(G)==D)
    L=lambda z:((3*z[0]-4*z[1])%D,(-2*z[0]+3*z[1])%D)
    seen=set();cycles=[]
    for z in sorted(G):
        if z in seen:continue
        path=[z];x=L(z)
        while x!=z:path.append(x);x=L(x)
        seen.update(path)
        ck('true_least_period_divides',m%len(path)==0)
        if len(path)==m:cycles.append(tuple(path))
    for eps in (F(2,71),F(4,83),F(3,37)):
        ok={};lens={}
        for z in G:
            dist=F(max(min(z[0],D-z[0]),min(z[1],D-z[1])),D)
            ck('actual_conjugacy_threshold_margin',abs(dist-eps)>F(16800,10**80));ok[z]=dist<eps
        for z in G:
            x=z;t=0
            while t<m and ok[x]:t+=1;x=L(x)
            lens[z]=t
            if t>=2:
                cen=lambda s:s-D if 2*s>D else s
                v=tuple(map(cen,z));w=tuple(map(cen,L(z)))
                ck('true_close_edge_carryfree',w==(3*v[0]-4*v[1],-2*v[0]+3*v[1]))
        hist=Counter();prior=0
        for i,u in enumerate(cycles):
            for j in range(i,len(cycles)):
                v=cycles[j]
                q=lambda x,y:lens[((x[0]-y[0])%D,(x[1]-y[1])%D)]
                K=max(q(x,y) for x in u for y in v)
                ck('true_cyclic_rephase_invariant',K==max(q(v[(b+1)%m],u[(a+m-1)%m]) for a in range(m) for b in range(m)))
                ck('true_full_track_iff_same_orbit',(i==j)==(K==m))
                if i!=j and K>q(u[0],v[0]):prior+=1
                hist[K]+=1 if i==j else 2
        ck('true_complete_ordered_orbit_pairs',sum(hist.values())==len(cycles)**2)
        if m>=3 and eps==F(3,37):ck('single_alignment_not_all',prior>0)
        summ.append((m,str(eps),len(cycles),dict(sorted(hist.items()))))
# All 2- and 3-way birthday index-collision moments by literal exhaustive enumeration with integer weights.
for r in (2,3,4):
  for l in (1,2,3):
    for w in ((1,1),(1,3),(2,5)):
      den=sum(w);sz=range(2)
      if r*l>10: continue
      hist=Counter()
      for obs in product(sz,repeat=r*l):
        h=[(obs[i*l:(i+1)*l].count(0),obs[i*l:(i+1)*l].count(1)) for i in range(r)]
        val=sum(math.prod(t[s] for t in h) for s in sz)
        hist[val]+=math.prod(w[v] for v in obs)
      d=den**(r*l);ey=sum(F(y*n,d) for y,n in hist.items());ey2=sum(F(y*y*n,d) for y,n in hist.items())
      sr=lambda q:sum(F(a,den)**q for a in w)
      ck('exact_r_shore_birthday_mean',ey==l**r*sr(r))
      # exact count when two tuples share exactly j word indices
      e2=l**r*(l-1)**r*sr(r)**2+sum(math.comb(r,j)*l**r*(l-1)**(r-j)*sr(2*r-j) for j in range(1,r+1))
      ck('exact_overlap_variance_contributions',ey2==e2)
      for j in range(1,r+1):ck('holder_overlap_integer',sr(2*r-j)**r<=sr(r)**(2*r-j))
      ck('Paley_Zygmund_collision_lower',(1-F(hist[0],d))*ey2>=ey*ey)
# Non-iid word minorization in a mixing Markov example; gap ABSOLUTELY fixed, no dependence on front scale.
P=Matrix([[R(1,3),R(2,3)],[1,0]]);pi=[R(3,5),R(2,5)]
for g in (1,2,3,4):
   T=P**(g+1);delta=min(T[a,b]/pi[b] for a,b in product(range(2),repeat=2))
   ck('positive_bridge_minorization',0<delta<=1)
   for h in range(1,10):
     for word in product(range(2),repeat=h):
        pword=pi[word[0]]*math.prod(P[a,b] for a,b in zip(word,word[1:]))
        if pword==0:continue
        for a in range(2):
            cond=T[a,word[0]]*math.prod(P[i,j] for i,j in zip(word,word[1:]))
            ck('exact_markov_arbitrary_horizon',cond>=delta*pword)
ck('zero_gap_wrong',P[1,1]==0 and pi[1]>0)
# All dictionary rectangles on short exact binary cycles, with periodic boundary and both independent alignments.
for k in (1,2,3):
  alphabet=2**k
  for m in range(2*k,2*k+5):
    U=2**m; kinds=Counter()
    for word in product((0,1),repeat=m):
       mask=0
       for i in range(m):
          key=sum(word[(i+j)%m]<<j for j in range(k));mask|=1<<key
       kinds[mask]+=1
    for allowed in range(1<<alphabet):
       comp=((1<<alphabet)-1)^allowed
       n=sum(cnt for mask,cnt in kinds.items() if not (mask&comp))
       p=sum(cnt for mask,cnt in kinds.items() if not (mask&allowed))
       steps=m//k;t=allowed.bit_count()
       ck('uniform_rectangle_language_cover',n*alphabet**steps<=U*t**steps and p*alphabet**steps<=U*(alphabet-t)**steps)
       ck('uniform_rectangle_product_bound',n*p*4**steps<=U*U)
# Rare marker optimum in fair full shift: exact DP and overlap-inclusive second moment for j consecutive zeros.
def avoid(n,j):
   z=[1]+[0]*(j-1)
   for _ in range(n):z=[sum(z)]+z[:-1]
   return sum(z)
for k in range(48,1024,13):
   b=k//4;j=(k-1).bit_length()+2;p=F(1,2**j)
   for h in (b-2,b+1,2*b-4):
      a=h-j+1
      if a<1:continue
      prob=1-F(avoid(h,j),2**h);mu=a*p
      mu2=mu+2*sum((a-d)*(F(1,2**(j+d)) if d<j else p*p) for d in range(1,a))
      ck('overlapping_rare_word_second_moment',prob*mu2>=mu*mu and prob<=mu)
      ck('constant_block_cost_X_Y',F(1,140)<prob<F(1,3))
      ck('false_independent_occurrence_gate',a==1 or prob!=1-(1-p)**a)
# One-sided map 2-to-one over a fixed base point: symbolic nontrivial independent shift order; counters an illegal lift shortcut.
ck('fixed_point_need_not_lift_at_period_one',all((1-s)!=s for s in (0,1)) and all((1-(1-s))==s for s in (0,1)))
print(json.dumps({'pinned':pins,'controls':dict(sorted(C.items())),'total':sum(C.values()),'native_geometry':summ,'scope':'exact small native orbit geometry via certified FM001 conjugacy; independent synthetic finite Gibbs/spectral-pressure ingredients, not numerical BGS limit'},sort_keys=True))
