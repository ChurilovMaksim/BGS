"""Finite independent-of-W6 constituent checks; never treats origin or signs as annealed."""
import itertools, math, json, random
from fractions import Fraction as F
import numpy as np
rng=random.Random(429318)
def ceildiv(x,y):return -((-x)//y)
crt=seams=adverse=intervals=conflictdeg=0
for d,ds in [(3,1),(11,1),(21,1),(45,2),(67,3),(101,5),(117,3)]:
 q=ceildiv(8*d,ds); a=q*ds;b=(q+1)*ds;per=q*b
 for s in range(-2*b-11,2*b+12):
  h=ceildiv(s,ds);alpha=h*ds-s
  for k in (-19,-1,0,1,7,23):
   i=q*ds*(h+(q+1)*k);j=(q+1)*ds*(h+q*k)
   assert 0<=alpha<ds and j-i-alpha==s and i%a==j%b==0
   crt+=1
 for m in (3*per+17,5*per+19,7*per+2*ds-1):
  P=set(range(0,m,a))|set(range(0,m,b));D=sorted(P);neigh={x:[] for x in D}
  # Exact cyclic boundary, without replacing the truncated grids by subgroups.
  for u,x in enumerate(D):
   for j in range(1,12):
    y=D[(u+j)%len(D)]
    if (y-x)%m>4*d:break
    neigh[x].append(y);neigh[y].append(x)
  degree=max(map(len,neigh.values()));assert degree<=8
  conflictdeg=max(conflictdeg,degree)
  # All wrap pieces, arbitrary starts and target shifts. Inspect a complete 2.8-period interval;
  # as proof guard is conservative, choose sufficient ~2.8 periods on clocks here when available.
  for j in range(211):
   start=rng.randrange(m); lag=rng.randrange(m); length=math.floor(2.95*per)
   # Find every admissible pair through full elementary CRT progression (two signed representatives).
   candidates=[]
   for sig in (lag,lag-m):
    h=ceildiv(sig,ds);A=h*ds-sig;base=q*ds*h
    for k in range(ceildiv(-base,per),ceildiv(m-base,per)):
     i=base+k*per;jj=i+h*ds;r=i+A
     if 0<=jj<m and 0<=r<m:
      assert i in P and jj in P and (jj-r-lag)%m==0
      if (r-start)%m+d<=length:candidates.append((r,i,jj,sig))
   assert candidates, (m,start,lag,d,ds,length)
   intervals+=1;seams+=int(any(z[3]!=lag for z in candidates))
   # A single truncated spacing can miss entire long-lag residue classes.
   if a//3<=lag%a<=a//2 and m%a==0: adverse+=1
  assert any(((lag%a)>ds and ((-lag)%a)>ds) for lag in range(a))
# Exact unbuffered single-period obstruction at compatible m.
for q,dlt in [(168,1),(181,2),(601,3)]:
 a=q*dlt;single=set(range(0,5*a,a));b=a//2
 assert all((j+v-i-u)%(5*a)!=b for i in single for j in single for u in range(dlt+1) for v in range(dlt+1));adverse+=1

# Every disjoint pair of (actual edges, conflicts) on four vertices and a large sample on five.
ng=marks=nr=0
for n in (4,5):
 pairs=list(itertools.combinations(range(n),2))
 pat=(itertools.product(range(3),repeat=len(pairs)) if n==4 else
      (tuple(rng.randrange(3) for _ in pairs) for _ in range(4500)))
 for z in pat:
  edges=[set() for _ in range(n)];confs=[set() for _ in range(n)]
  for i,(u,v) in enumerate(pairs):
   if z[i]:
    target=(edges if z[i]==1 else confs);target[u].add(v);target[v].add(u)
  if any(not x for x in edges):continue
  # Pair survival for every vertex, not an independence assumption on different events.
  w=[min(x) for x in edges];c=[0]*n; best=0
  for mask in range(1<<n):
   take={i for i in range(n) if mask>>i&1 and all(not(mask>>u&1) for u in confs[i])}
   both=[i for i in range(n) if i in take and w[i] in take];best=max(best,len(both))
   for i in both:c[i]+=1
   assert all(not(confs[i]&take) for i in take)
   assert all(any(v in take for v in edges[i]) for i in both)
   marks+=1
  b0=max(map(len,confs))
  assert all(c[i]==2**(n-len({i,w[i]}|confs[i]|confs[w[i]])) for i in range(n))
  assert best*2**(2+2*b0)>=n
  ng+=1;nr+=n

# True L=(3,-4;-2,3) hyperbolic, exact rational periodic anchor and coherent displacement;
# verify deeply buried subports and buffering past an endpoint, including very large unreduced lifts.
L=(3,-4,-2,3);I=(1,0,0,1)
def mm(A,B):return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def mv(A,v):return (A[0]*v[0]+A[1]*v[1],A[2]*v[0]+A[3]*v[1])
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def mod(x):return tuple(a%1 for a in x)
def solve(A,v):
 a,b,c,d=A;det=a*d-b*c
 return (F(1,det)*(d*v[0]-b*v[1]),F(1,det)*(-c*v[0]+a*v[1]))
M=[I]
for _ in range(85):M.append(mm(M[-1],L))
deep=wrapbits=0;maxv=F(0)
for k in (3,7,11,22,37,59,80):
 T=M[k];A=(T[0]-1,T[1],T[2],T[3]-1)
 for z in range(12):
  Q=mod(solve(A,[rng.randint(-999,999) for _ in (0,1)]));v=solve(A,[F(rng.randint(-6,6),11) for _ in (0,1)])
  assert mod(mv(T,Q))==Q
  X=add(Q,v)
  for t in range(k):
   Z=mod(mv(M[t],Q));vt=mv(M[t],v);maxv=max(maxv,*map(abs,vt));assert max(map(abs,vt))<4
   for delta in (0,1,2,4):
    assert mod(mv(M[t+delta],X))==mod(mv(M[delta],add(Z,vt)))
    deep+=1
   wrapbits=max(wrapbits,*[abs(math.floor(x)).bit_length() for x in mv(M[t],Q)])
assert wrapbits>120
# Ordinary finite Fourier graph alias; the extra repeated slots are NOT independent physical roots.
rr=np.random.default_rng(12873);graph=0;maxerr=0.;strict=0
for p in (2,3,5,7):
 for coeff in [(1,1),(1,3),(5,5),(0,0),(2,-3),(7,0),(-2,4)]:
  for _ in range(4):
   H=rr.integers(-5,6,(p,p,p))+1j*rr.integers(-5,6,(p,p,p))
   Hhat=np.fft.fftn(H)/p**3
   G=np.array([H[x,(coeff[0]*x)%p,(coeff[1]*x)%p] for x in range(p)])
   ghat=np.fft.fft(G)/p;alias=np.zeros(p,dtype=complex)
   for u,v,w in itertools.product(range(p),repeat=3):
    alias[(u+coeff[0]*v+coeff[1]*w)%p]+=Hhat[u,v,w]
   err=max(abs(alias-ghat));maxerr=max(maxerr,float(err));assert err<1e-12
   assert sum(abs(ghat))<=np.sum(abs(Hhat))+1e-11
   strict+=int(sum(abs(ghat))+1e-4<np.sum(abs(Hhat)));graph+=1
print(json.dumps(dict(signed_integer_CRT_pairs=crt,noncompatible_period_interval_checks=intervals,
 seam_adjusted_intervals=seams,max_actual_grid_conflict_degree=conflictdeg,single_grid_adverse=adverse,
 conflict_incidence_graphs=ng,individual_pair_isolation_counts=nr,all_pattern_markings=marks,
 exact_physical_deep_buffer_tests=deep,max_unreduced_wrap_bits=wrapbits,max_real_displacement=str(maxv),
 enlarged_ordinary_character_graph_aliases=graph,strict_nonindependent_restrictions=strict,
 maximum_alias_residual=maxerr),sort_keys=True,indent=2))
