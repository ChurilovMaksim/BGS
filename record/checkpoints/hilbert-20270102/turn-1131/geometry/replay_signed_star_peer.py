"""Independent exact toral short-lag recovery, degeneracy and no-isolated-vertex inverse tests."""
from fractions import Fraction as F
import itertools,math,json,random
rng=random.Random(277)
L=(3,-4,-2,3);Li=(3,4,2,3);I=(1,0,0,1)
def mult(A,B):return(A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def vec(A,v):return(A[0]*v[0]+A[1]*v[1],A[2]*v[0]+A[3]*v[1]);
def powL(h):
 a=I;z=L if h>=0 else Li;h=abs(h)
 while h:
  if h%2:a=mult(a,z)
  z=mult(z,z);h//=2
 return a
def sub(x,y):return(x[0]-y[0],x[1]-y[1])
long=short=branch=drop=runz=0
for m in (221,257,479,5003):
 P=powL(m);eye=(P[0]-1,P[1],P[2],P[3]-1);det=eye[0]*eye[3]-eye[1]*eye[2];den=abs(det);ad=(eye[3],-eye[1],-eye[2],eye[0]);y0=vec(ad,(1,1));y=tuple(((-1 if det<0 else 1)*x)%den for x in y0);G=[]
 for _ in range(m):G.append(y);y=tuple(x%den for x in vec(L,y))
 assert y==G[0]
 for sign in (-1,1):
  center=lambda v:tuple(((x+den//2)%den-den//2) if sign==1 else -((-x+den//2)%den-den//2) for x in v)
  def vst(a,t):return center(sub(G[(t+a)%m],G[t%m]))
  for b in (-17,-9,-3,-1,1,2,11,18):
   vs=[vst(b,t) for t in range(m)];good=[vec(L,vs[t])==vs[(t+1)%m] for t in range(m)];start=[t for t,x in enumerate(good) if x and not good[t-1]];assert start
   for t0 in start:
    D=0
    while good[(t0+D)%m]:D+=1
    if D<100:continue
    runz+=1;k=math.ceil(20/abs(b)); assert 20<=abs(k*b)<=40 and 20<=abs((k+1)*b)<=60
    for z in (-2,-1,0,1,2):
     t=t0+D//2+z
     for off1,off2 in ((-7,4),(1,-1),(8,3),(-10,11)):
      t1=t+off1;t2=t+b+off2
      a1=vec(powL(t-t1),vst((k+1)*b,t1));a2=vec(powL(t+b-t2),vst(k*b,t2));v=sub(a1,a2)
      if center(a1)!=a1 or center(a2)!=a2 or center(v)!=v:drop+=1;continue
      assert a1==vst((k+1)*b,t) and a2==vst(k*b,t+b) and v==vs[t%m]
      assert vec(powL(t0-t),v)==vs[t0%m] and vec(powL(t0+D-t),v)==vs[(t0+D)%m]
      assert center(vec(powL(t0-1-t),v))!=vec(powL(t0-1-t),v) and center(vec(powL(t0+D+1-t),v))!=vec(powL(t0+D+1-t),v)
      short+=1
    for rep in range(13):
     t1=rng.randrange(m);e1=rng.choice((-1,1))*rng.randint(0,30);e2=rng.choice((-1,1))*rng.randint(0,30);A=vec(powL(e1),vst((k+1)*b,t1-e1));B=vec(powL(e2),vst(k*b,t1+b-e2));C=sub(A,B)
     if center(A)==A and center(B)==B and center(C)==C:assert C==vst(b,t1);branch+=1
     else:drop+=1
# All graphs up to five vertices, brute compare vertex Möbius with the no-isolate support, and a minimal edge cover by deletion.
graphs=mob=stars=0
for n in range(2,6):
 ee=list(itertools.combinations(range(n),2));mask=(1<<n)-1
 for gm in range(1<<len(ee)):
  edges=[(1<<a)|(1<<b) for j,(a,b) in enumerate(ee) if gm>>j&1]
  def val(m):
   z=sum((i+1)**2 for i,e in enumerate(edges) if e&m==e);return (z%7 if z else 0)
  full=0
  for m in range(1<<n):
   s=m;v=0;ordr=m.bit_count()
   while True:
    v+=((-1)**(ordr-s.bit_count()))*val(s)
    if not s:break
    s=(s-1)&m
   inc=0
   for e in edges:
    if e&m==e:inc|=e
   if inc!=m:assert v==0
   full+=v;mob+=1
  assert full==val(mask)
  occ=0
  for e in edges:occ|=e
  if occ==mask:
   chosen=edges[:]
   for e in edges:
    alt=[x for x in chosen if x!=e];cov=0
    for t in alt:cov|=t
    if cov==mask:chosen=alt
   deg=[sum(e>>k&1 for e in chosen) for k in range(n)]
   assert all(deg) and all(any(deg[k]==1 for k in range(n) if e>>k&1) for e in chosen);stars+=1
  graphs+=1
# Complete flag count in cubically clipped planar line arrangements with parallel families,
# multiply concurrent intersections, duplicate lines and tight clipping at a single corner.
arr=flags=0
for n in range(1,9):
 for trial in range(7):
  ax=[(1,0,i) for i in [*range(-n,n+1),n,n]];ay=[(0,1,i) for i in (-n,0,n)];diag=[(i,1,0) for i in range(-n,n+1)];extra=[(rng.randint(-n,n),1,rng.randint(-n,n)) for _ in range(5)];lines=list(set(ax+ay+diag+extra));pts={l:set() for l in lines};bounds={(-1,0,-n),(1,0,n),(1,0,-n),(0,1,n),(0,1,-n)}
  for a,b in itertools.combinations(lines,2):
   v=a[0]*b[1]-a[1]*b[0]
   if v==0:continue
   x,y=F(a[2]*b[1]-a[1]*b[2],v),F(a[0]*b[2]-a[2]*b[0],v)
   if abs(x)<=n and abs(y)<=n:pts[a].add((x,y));pts[b].add((x,y))
  count=sum(2*max(0,len(ps)-1)*(1 if l in bounds else 2) for l,ps in pts.items());assert count<=4*len(lines)**2
  arr+=1;flags+=count
print(json.dumps(dict(genuine_long_self_runs=runz,exact_short_lag_relay_recoveries=short,unrelated_witness_congruences=branch,invalid_outside_lifts_rejected=drop,all_graphs=graphs,vertex_inversion_subsets=mob,minimal_star_covers=stars,degenerate_planar_arrangements=arr,complete_face_flags=flags),sort_keys=True,indent=2))
