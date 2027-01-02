"""Independent geometric native checks and exact finite symbolic pressure/anchor counter-controls. Not an asymptotic numerical proof or evaluation of a signed physical amplitude."""
from collections import Counter,defaultdict
from pathlib import Path
from fractions import Fraction as F
import hashlib,itertools,math,json,numpy as np
C=Counter(); A=Counter(); details=[]
def ck(k,t,n=1):
 if not bool(np.all(t)):raise ValueError(k)
 C[k]+=int(n)
def wit(k,t):A[k]+=int(t)
f=Path('jan2-signed-residual/native_connected_flight_pressure_spectrum_and_motif_thresholds_loopless.md');sha='e1f3f946a8aab694a3051571efd5b28df1debabb57245f46336ead90e6c1d349';ck('canonical loopless SHA',hashlib.sha256(f.read_bytes()).hexdigest()==sha)
# Actual unperturbed cat geometry on linear root labels. Direct torus-grid denominator from det/gcd; independent of breadth-first group orbit generation and floating remainders.
L=np.array([[3,-4],[-2,3]],np.int64);eye=np.eye(2,dtype=np.int64);alpha=3+math.sqrt(8);cache={}
for d in range(1,7):
 Q=np.linalg.matrix_power(L,d)-eye;d0=abs(int(Q[0,0]*Q[1,1]-Q[0,1]*Q[1,0]));q=d0//math.gcd(*map(int,Q.ravel())); grid=np.array(list(itertools.product(range(q),repeat=2)),np.int64);g=grid[((grid@Q.T)%q==0).all(axis=1)];ck('entire G_d independent direct grid',len(g)==d0,len(g));cache[d]=(q,g)
for m in (6,8,9,10,12):
 Q=np.linalg.matrix_power(L,m)-eye;Q=Q.astype(object);D=int(abs(Q[0,0]*Q[1,1]-Q[0,1]*Q[1,0]));Adj=np.array([[Q[1,1],-Q[0,1]],[-Q[1,0],Q[0,0]]],dtype=object);nd=[]
 for w in [(0,0),(1,0),(0,1),(3,-2),(7,3),(-11,6),(55,32)]:
  x=np.array([int(t%D) for t in Adj@np.array(w,dtype=object)],np.int64);ck('test anchor in true G_m',all(int(t)%D==0 for t in Q@x));
  for d,(q,g) in cache.items():
   if d==m or m%d:continue
   ck('proper divisor G_d denominator divides native common denominator',D%q==0);z=(g*(D//q)-x)%D;inside=np.ones(len(g),dtype=bool)
   for v in range(m+1):
    z=(z+D//2)%D-D//2;inside&=(40*np.abs(z)<D).all(axis=1);count=int(inside.sum()); bound=1 if v>=d else math.floor(3*(1+alpha**(d-v)));ck('true small-radius G_d cap v>=d or earlier strip bound',count<=bound);wit('ball may contain a proper node near full duration',v>m/2 and count>0);wit('zero proper contamination false at special real anchor',w==(0,0) and v==m and count==1);nd.append(count);z=(z@L.T)%D
 details.append((m,max(nd)))
# Nonconstant binary Gibbs toy with exponents a=-log(6/11)> 3log2/4. Use exact integer masses, actual circular-word least periods, and prefix Bowen balls. This is separate from native hyperbolic geometry.
for m in range(3,14):
 mask=(1<<m)-1;roots=list(range(1<<m));weights=[5**x.bit_count()*6**(m-x.bit_count()) for x in roots];Z=11**m;least=[]
 for x in roots:
  zz=x;d=0
  while True:
   zz=((zz<<1)&mask)+(zz>>(m-1));d+=1
   if zz==x:break
  least.append(d)
 ck('product Gibbs normalization',sum(weights)==Z)
 for v in range(1,m+1):
  f={a:F(5**a.bit_count()*6**(v-a.bit_count()),11**v) for a in range(1<<v)};bm=Counter();pm=Counter();gd=Counter()
  for x,p,d in zip(roots,weights,least):
   a=x>>(m-v);bm[a]+=p
   if d<m:pm[a]+=p
   for e in range(d,m//2+1,d):
    if m%e==0:gd[a,e]+=1
  for a,fa in f.items():
   ck('exact Gibbs ball = f(anchor)',F(bm[a],Z)==fa);ck('floating inverse f anchor load = 1',F(bm[a],Z)/fa==1);wit('uncompensated raw anchor load strictly less than one',F(bm[a],Z)<1)
   ub=F(0);nn=0
   for d in range(1,m//2+1):
    if m%d:continue
    cap=(1<<max(d-v,0));ck('proper prefix cardinal cap on each divisor',gd[a,d]<=cap);ub+=cap*F(6,11)**(m-v);nn+=1
   ck('proper mass/anchor upper at every v incl v>m/2',F(pm[a],Z)<=fa*ub);wit('proper anchors can carry the whole ball at v=m',v==m and pm[a]>0 and pm[a]==bm[a]);
  for k in (2,3,4,5,7):
   mom=sum(fa**k for fa in f.values());ck('exact all-k symbolic motif pressure',mom==F(5**k+6**k,11**k)**v);cke=sum(F(bm[a],Z)*f[a]**k for a in f);ck('raw extra anchor adds one pressure power',cke==F(5**(k+1)+6**(k+1),11**(k+1))**v and cke<mom);ck('strict AGG overlap pressure inequalities without floats',(5**(k+1)+6**(k+1))**k < (5**k+6**k)**(k+1));
# Bipartite directed true/ enlarged edge types; all connected requirements, exact arbitrary nonuniform finite pi.
w=[1,3,6,9];Z=sum(w);E=[[0,1,1,0],[1,0,0,1],[0,1,0,1],[1,0,1,0]];Q=[[int(i==j or E[i][j]) for j in range(4)] for i in range(4)];S=[[int(Q[i][j] or Q[j][i]) for j in range(4)] for i in range(4)];deg=[sum(y*b for y,b in zip(w,row)) for row in S]
for k in range(2,7):
 pats=[[(i,i+1,i%2) for i in range(k-1)],[(0,i,0) for i in range(1,k)],[(i,(i+1)%k,i%2) for i in range(k)],[(i,j,(i+j)%2) for i in range(k) for j in range(i+1,k)]]
 for pat in pats:
  num=0
  for tt in itertools.product(range(4),repeat=k):
   if all((E,Q)[q][tt[i]][tt[j]] for i,j,q in pat):num+=math.prod(w[i] for i in tt)
  star=sum(u*d**(k-1) for u,d in zip(w,deg));ck('oriented selected motif vs literal exact star upper',num<=star);wit('orientation matters to single root tuple',E[0][2]!=E[2][0]);wit('including self-loops in primitive theorem is false',sum(w[i]*E[i][i] for i in range(4))==0)
for k in A:ck('active witness: '+k,A[k]>0)
print(json.dumps({'canonical':sha,'counts':dict(C),'total':sum(C.values()),'negative':dict(A),'physical_sample_max_proper':details,'scope':'True native-period torus sets counted with exact lattice geometry; analytic pressure bounds supported separately by nonconstant symbolic Gibbs and fixed abstract weighted-mask exact controls, not by replacing physical W6 or invoking independence.'},sort_keys=True,indent=2))
