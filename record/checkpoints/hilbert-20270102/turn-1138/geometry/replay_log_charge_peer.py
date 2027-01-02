"""Different tests from author, for c1fa9edf, including signed charges and nontrivial virtual-slot identifications."""
import itertools,random,math,cmath,json
from fractions import Fraction as F
import numpy as np
rng=random.Random(286561)
mods=ordinary=neg=0
for K in (3,4,5,7,11,17,29):
 for a in (1,2,5):
  P=K*K*a;R=sorted({a*s for s in range(K)}|{K*a*t for t in range(K)})
  pts=set(j+e for j in R for e in range(a+1));assert max(pts)<P
  for lag in range(-P-2,P+3):
   u=lag//a; rem=lag%a
   s=(-u)%K;t=((u+s)//K)%K
   x=s*a;y=t*K*a+rem
   assert x in pts and y in pts and (y-x-lag)%P==0;mods+=1
  for r in range(41):
   m=(rng.randrange(21,46))*P+rng.randrange(1,P);lag=rng.randrange(m);start=rng.randrange(m)
   ok=False
   for b in (lag,lag-m):
    s=(-((b//a)%K))%K;t=(((b//a)+s)//K)%K;x=s*a;y=t*K*a+(b%a)
    for h in range(m//P):
     i=h*P+x;j=i+b
     if 0<=j<m//P*P and j%P==y and (i-start)%m<=10*P:ok=True;neg+=int(b<0);break
   assert ok;ordinary+=1
# Exact circle masks with same-shore vertices at separation >=20P, mixed cores at coincident dates allowed.
graphs=stars=surv=emptyshore=0
for case in range(380):
 K=rng.randrange(3,8);a=1;P=K*K+0;m=71*P+3;V=[(s,i) for s in range(2) for i in rng.sample(range(70),5)]
 # sample a vertex star forest, random colors and date classes, retaining only true eligible edges
 order=list(range(10));rng.shuffle(order);E=[]
 for x,y in zip(order[::2],order[1::2]):
  s,i=V[x];r,j=V[y]
  if s==r and min((i-j)%71,(j-i)%71)<21:continue
  E.append((x,y))
 if not E:continue
 C={}
 for x,y in E:
  a1=rng.randrange(P);a2=rng.randrange(P)
  C[x]=((V[x][1]+1)*P)%m;C[y]=(V[y][1]*P+a2+P-a1)%m
 S=sorted(C);cs={u:{v for v in S if u!=v and V[u][0]==V[v][0] and min((C[u]-C[v])%m,(C[v]-C[u])%m)<P} for u in S}
 for u,v in E:
  assert v not in cs[u];required=len({u,v}|cs[u]|cs[v]);assert required<=26;stars+=1
 subcover=0
 for bits in range(1<<len(S)):
  sel={u for i,u in enumerate(S) if bits>>i&1}
  take={u for u in sel if not(cs[u]&sel)};T={v for e in E if set(e)<=take for v in e}
  if T and len({V[u][0] for u in T})==1:emptyshore+=1
  subcover=max(subcover,len(T))
 assert subcover;surv+=subcover;graphs+=1
# Full integer list (including 41 divisibility), positive repeated neutral test vs true phase.
charges=exception=largestar=0
for p in (-82,-41,-7,-3,-1,1,2,3,7,41,82):
 for k in (-82,-41,-7,-3,-1,1,2,3,7,41,82):
  assert (0 not in (2*p,2*k,p+k))==(p+k!=0)
  charges+=1;exception+=(p+k==0)
  for n in range(3,53):
   assert math.log(3+2*math.sqrt(2))-n/2*math.log(5)<-.21*n;largestar+=1
assert all(abs((3+4j)/5*(((3+4j)/5).conjugate())-1)<1e-12 for _ in range(2))
# Single repeated physical anchor across two circuits: full finite (Z/p)^2 group L-equivariant graph.
L=np.array([[3,-4],[-2,3]],dtype=object);alias=0;bad=0;maxerr=0
rr=np.random.default_rng(952)
for p in (2,3,5):
 for a,b in [(0,2),(3,3),(4,9),(11,19)]:
  A=np.asarray(np.linalg.matrix_power(L,a)%p,dtype=int);B=np.asarray(np.linalg.matrix_power(L,b)%p,dtype=int)
  H=rr.integers(-2,3,size=(p,)*6)+1j*rr.integers(-2,3,size=(p,)*6)
  HF=np.fft.fftn(H)/p**6; G=np.zeros((p,p),complex);C=np.zeros_like(G)
  for x in itertools.product(range(p),repeat=2):
   G[x]=H[x+tuple(A@x%p)+tuple(B@x%p)]
  for f in itertools.product(range(p),repeat=6):
   l=tuple((f[:2]+A.T@f[2:4]+B.T@f[4:])%p);C[l]+=HF[f]
  er=max(abs(np.fft.fftn(G)/p**2-C).flat);maxerr=max(maxerr,float(er));assert er<1e-11
  assert abs(C).sum()<=abs(HF).sum()+1e-11
  bad+=int(abs(G.mean()-H.mean())>1e-6);alias+=1
print(json.dumps(dict(difference_cover_integer_classes=mods,nonperiodic_macro_calendars=ordinary,negative_integer_seam_witnesses=neg,
 mixed_chronological_core_graphs=graphs,typed_retained_edges_tested=stars,maximum_retained_vertices_sum=surv,
 possible_whole_clock_free_shores=emptyshore,integer_charge_pairs=charges,resonant_exceptions=exception,large_star_constants=largestar,
 actual_L_graph_character_restrictions=alias,independent_slot_adverse=bad,max_alias_error=maxerr),sort_keys=True,indent=2))
