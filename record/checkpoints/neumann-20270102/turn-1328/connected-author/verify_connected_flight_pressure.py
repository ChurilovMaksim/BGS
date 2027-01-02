"""Finite models distinguish true root/contact algebra from asymptotic Gibbs claims; no root resampling in operator which is transformed."""
from collections import Counter,defaultdict,deque
from fractions import Fraction as F
import numpy as np, itertools, math,json, random
random.seed(77051);C=Counter();N=Counter();errs={};ex=[]
def ck(k,t,n=1):
 if not t: raise ValueError(k)
 C[k]+=int(n)
def eq(k,a,b,tol=4e-9):
 a,b=np.broadcast_arrays(a,b);z=float(np.max(abs(a-b)));errs[k]=max(errs.get(k,0),z);ck(k,z<tol,a.size)
def no(k,t):
 if t:N[k]+=1
def epart(x,k):
 d=[1.]+[0.]*k
 for y in x:
  for j in range(k,0,-1):d[j]+=y*d[j-1]
 return d[-1]*math.factorial(k)
def getroots(L,m):
 B=np.linalg.matrix_power(L,m)-np.eye(2,dtype=np.int64);J=np.array([[B[1,1],-B[0,1]],[-B[1,0],B[0,0]]]);D=abs(int(B[0,0]*B[1,1]-B[0,1]*B[1,0]));q=deque([(0,0)]);S={(0,0):(0,0)}
 while q:
  x=q.popleft()
  for i in range(2):
   t=tuple((x+J[:,i])%D)
   if t not in S:S[t]=tuple(a+int(j==i) for j,a in enumerate(S[x]));q.append(t)
 ck('entire true root set',len(S)==D); return D,np.array(list(S)),np.array(list(S.values()))
L=np.array([[3,-4],[-2,3]],np.int64)
for m in range(1,5):
 D,g,_=getroots(L,m);inte=np.full((D,D),-1,dtype=np.int32);inte[tuple(g.T)]=np.arange(D);rot=inte[tuple((g@L.T%D).T)];gs=np.array([np.arange(D)]);S=[np.arange(D)]
 for _ in range(m-1):S.append(rot[S[-1]])
 S=np.array(S);orbi=np.min(S,axis=0);reps,where=np.unique(orbi,return_inverse=True);size=np.bincount(where);primitive=size[where]==m;K=len(reps);dd=(g[:,None,:]-g[None,:,:])%D;diff=inte[dd[:,:,0],dd[:,:,1]]
 ctr=(g+D//2)%D-D//2;y=ctr@L.T;cl=(y==(y+D//2)%D-D//2).all(axis=1)
 for v in range(1,m+1):
  good=np.logical_or.reduce([np.logical_and.reduce([cl[S[(i+j)%m]] for j in range(v)]) for i in range(m)])
  b=np.logical_or.reduce([good[diff[:,s]] for s in S]);b=b&(where[:,None]!=where[None,:])&primitive[:,None]&primitive[None,:];q=b|(where[:,None]==where[None,:])
  bO=b[np.ix_(reps,reps)];qO=q[np.ix_(reps,reps)];ck('genuine orbit quotient, time-origin invariance',np.array_equal(b,bO[np.ix_(where,where)]),D*D)
  if v==m:ck('no full-duration distinctly primitive mask',not b.any() and q.any(),D*D)
  # Strictly inner two-sided radius, small enough to exclude real lift jumps in the difference of two ball points.
  rad=.061;inner=(np.abs(ctr)<rad*D).all(axis=1);ballon=np.logical_and.reduce([inner[S[j%m]] for j in range(v+1)]);ball=ballon[diff];ck('anchor symmetry',np.array_equal(ball,ball.T),D*D)
  pi=(1+.3*np.cos(np.min(S,axis=0)*1.253));pi=pi/pi.sum();u=np.bincount(where,weights=pi);bs=np.sqrt(u[:,None]*u[None,:])*bO;qs=np.sqrt(u[:,None]*u[None,:])*qO;f=ball@pi;load=np.max((pi/f)@ball)
  ck('full anchor mass positive',np.min(f)>0)
  cmass={2:0.,3:0.};low=0.
  for x in range(D):
   group=np.bincount(where,weights=pi*(ball[x]&primitive),minlength=K);pos=group>0;mx=group.max()
   if pos.any():
    iy=np.flatnonzero(pos);comp=bO[np.ix_(iy,iy)];ck('inner primitive orbit contacts are complete off diagonal',np.all(comp|np.eye(len(iy),dtype=bool)),comp.size)
    low=max(low,group.sum()-mx)
   for z in cmass:cmass[z]+=pi[x]/f[x]*epart(group[pos],z)
  for z in cmass:cmass[z]/=load
  deg=(bO|bO.T)@u; pc2=np.sum(u[:,None]*u[None,:]*bO);aa=(bO&bO.T);L3=np.sqrt(u[:,None]*u[None,:])*aa;pc3=float(np.trace(L3@L3@L3));ck('anchored lower for exact primitive 2-motif',pc2+1e-12>=cmass[2]);ck('anchored lower for true reciprocal 3-clique',pc3+1e-12>=cmass[3])
  for mask,rel in ((bO,bs),(qO,qs)):
   if mask.any():
    if K<100:ev=np.linalg.eigvals(rel);la=float(max(abs(ev)));op=float(np.linalg.norm(rel,2))
    else:
     from scipy.sparse.linalg import eigs,svds
     if np.max(np.sum(mask,axis=1))<=1:la=float(max(abs(np.diag(rel))));op=float(np.max(abs(rel)))
     else:la=float(abs(eigs(rel,k=1,which='LM',v0=np.sqrt(u),return_eigenvectors=False)[0]));op=float(max(svds(rel,k=1,v0=np.sqrt(u),return_singular_vectors=False)))
    ck('true clique lower vs Perron vs two-sided Schur',low-1e-10<=la<=op+1e-10 and op<=max((mask|mask.T)@u)+1e-10)
    es=np.sum(rel**2);ck('stable-rank direct energy',es/op**2>=1-1e-10)
  if m<=3:
   # Within the genuine complex orbit matrix all cyclic phases cancel only on contraction.
   w=np.sqrt(u);ph=(np.arange(K)**2+5)%27/27;cp=np.exp(2j*np.pi*(ph[:,None]-ph[None,:]));pZ=3.625;B=pZ*bs*cp;Q=pZ*qs*cp
   for word in itertools.product(range(4),repeat=3):
    ks=(B,Q,B.conj().T,Q.conj().T);ms=(bO,qO,bO.T,qO.T);result=np.trace(ks[word[0]]@ks[word[1]]@ks[word[2]])/pZ**3;eff=np.einsum('ij,jk,ki,i,j,k->',ms[word[0]].astype(float),ms[word[1]].astype(float),ms[word[2]].astype(float),u,u,u,optimize=True)
    eq('all mixed signed cyclic words exact',result,eff)
   # For small groups perform the literal Fourier change in oriented kernel, not just its spectrum after a phase reset.
   if D<=32:
    _,_,dual=getroots(L.T,m);Fmat=np.exp(2j*np.pi*((dual@g.T)%D)/D);beta=np.sqrt(pZ*pi)*np.exp(2j*np.pi*np.array(ph)[where])
    real=Fmat@(np.outer(beta,beta.conj())*b)@Fmat.conj().T/(D*pZ);eq('actual root Fourier HS energy',np.linalg.norm(real,'fro')**2,np.sum(bs**2));eq('actual full Bloch fourth moment',np.trace(np.linalg.matrix_power(real@real.conj().T,2)),np.trace(np.linalg.matrix_power(bs@bs.T,2)))
  no('distinct B collapses at v=m unlike Q',v==m and qO.any() and not bO.any())
  ex.append([m,v,D,round(pc2,7),round(pc3,7),round(low,8)])
# Nonvacuous genuine primitive cliques at m=5: no all-pairs table is materialised.
m=5;D,g,_=getroots(L,m);idx={tuple(z):j for j,z in enumerate(g)};rot=np.array([idx[tuple(x)] for x in g@L.T%D]);S=np.array([np.arange(D),rot,rot[rot],rot[rot[rot]],rot[rot[rot[rot]]]])
orb=np.min(S,axis=0);pr=(rot!=np.arange(D));pi=(1+.3*np.cos(1.253*orb));pi/=pi.sum();ct=(g+D//2)%D-D//2
for v in (1,2,3):
 good=np.logical_and.reduce([(np.abs(ct[S[j]])<.061*D).all(axis=1) for j in range(v+1)]);disp=g[good]
 for x in random.sample(range(D),45):
  nodes=np.array([idx[tuple(z)] for z in (disp+g[x])%D]);nodes=nodes[pr[nodes]];orbs=sorted(set(orb[nodes]));bmass=[sum(pi[nodes[orb[nodes]==w]]) for w in orbs]
  for i in nodes:
   for j in nodes:
    if orb[i]==orb[j]:continue
    z=idx[tuple((g[i]-g[j])%D)];A=ct[z].copy()
    for t in range(v):
     A=A@L.T
     ck('native primitive clique has real multi-edge clean run in both directions',np.array_equal(A,ct[S[t+1,z]]))
  if len(bmass)>=3:
   bb=np.sqrt(np.outer(bmass,bmass));np.fill_diagonal(bb,0);vals=np.linalg.eigvalsh(bb)
   ck('positive true clique lower, finite principal minor',0<sum(bmass)-max(bmass)<=vals[-1]+1e-14)
   no('genuine anchor clique lower is nonvacuous',epart(bmass,3)>0)
# Exhaustive integer tree-to-star tests with graph weights and orientation.
def pruf(left,n):
 deg=[1]*n
 for a in left:deg[a]+=1
 edges=[]
 for p in left:
  j=next(s for s in range(n) if deg[s]==1);edges.append((j,p));deg[p]-=1;deg[j]=0
 edges.append(tuple(s for s in range(n) if deg[s]==1));return edges
def thom(edges,A,w):
 k=len(edges)+1
 def rec(i,dad):
  child=[v if u==i else u for u,v in edges if (u==i and v!=dad) or (v==i and u!=dad)]
  f=w.copy()
  for t in child:f*=A@rec(t,i)
  return f
 return sum(rec(0,-1))
for M in (3,7):
 w=np.array([random.randint(1,4) for _ in range(M)],dtype=object)
 for it in range(3):
  b=np.array([[random.random()<.48 for _ in range(M)] for _ in range(M)]);A=(b|b.T).astype(object);degree=A@w
  for k in range(2,7):
   for name in itertools.product(range(k),repeat=k-2):
    E=pruf(name,k);cnt=thom(E,A,w);star=sum(w*(degree**(k-1)));ck('all labelled trees under weighted star moment',cnt<=star)
    if M==3 and k<=4:
     direct=sum(math.prod(w[x] for x in I) for I in itertools.product(range(M),repeat=k) if all(A[I[i],I[j]] for i,j in E));ck('independent exact graph enumeration',cnt==direct,M**k)
     if k>=3:no('positive tree events are not independent edge probabilities',cnt*sum(w)**(k-2)!=sum(w*degree)**(k-1))
# Word cylinders: raw connected requirements and original distinction of cyclic geometries from symbolic pressure.
for m in (5,8,10):
 for v in sorted(set((1,2,m//2,m-1,m))):
  for aa in (F(1,2),F(2,5)):
   words=list(itertools.product((0,1),repeat=m));wb={W:aa**sum(W)*(1-aa)**(m-sum(W)) for W in words};cells=defaultdict(list)
   for w in words:cells[w[:v]].append(w)
   f={s:sum(wb[w] for w in ss) for s,ss in cells.items()}; op=max(f.values());hs=sum(z*z for z in f.values());ck('exact zero temperature Perron for synchronized cylinder',op==max(aa,1-aa)**v);ck('exact stable rank',hs/op**2==((aa**2+(1-aa)**2)/max(aa,1-aa)**2)**v)
   orb={w:min(w[i:]+w[:i] for i in range(m)) for w in words};primitive={w:len({w[i:]+w[:i] for i in range(m)})==m for w in words}
   for k in range(2,8):
    raw=sum(x**k for x in f.values());ck('exact all-collision pressure',raw==(aa**k+(1-aa)**k)**v,len(f))
    cnt=0.;anch=0.;naive=0.
    for s,ss in cells.items():
     occ=defaultdict(float)
     for w in ss:
      if primitive[w]:occ[orb[w]]+=float(wb[w])
     h=epart(occ.values(),k);cnt+=h;anch+=sum(float(wb[w]/f[s]) for w in ss)*h;naive+=float(f[s])*h
    eq('reciprocal-anchor integrates exactly on Gibbs classes',cnt,anch);no('extra anchor without reciprocal loses one full power',abs(cnt-naive)>.00001)
    if k>=3:
     no('connected clique is not product of all edge pressures',raw!=hs**(k*(k-1)//2))
     ck('strict normalized pressure separation',(aa**(k+1)+(1-aa)**(k+1))**k < (aa**k+(1-aa)**k)**(k+1))
    if v==m:ck('zero distinct clique on complete word',cnt==0)
# Exact higher motif first occurrence: any connected pattern on k equals is a single k-bin collision. Occupancy cap DP.
def forbidden(M,q,k):
 a=[0]*(q+1);a[0]=1
 for m in range(M):
  b=[sum(math.comb(j,r)*a[j-r] for r in range(min(k-1,j)+1)) for j in range(q+1)];a=b
 return F(a[q],M**q)
for M in (11,29,79,157):
 for k in (2,3,4,5):
  for scale in (.7,1.3,1.8):
   q=max(k,round(scale*M**(1-1/k)));p=F(1,M**(k-1));mean=math.comb(q,k)*p; b1=b2=F(0)
   for r in range(1,k+1):
    pairs=math.comb(q,k)*math.comb(k,r)*math.comb(q-k,k-r);b1+=pairs*p*p
    if r<k:b2+=pairs*F(1,M**(2*k-r-1))
   z=float(forbidden(M,q,k));ck('exact occupancy with true overlap Poisson bound',abs(z-math.exp(-float(mean)))<=float(b1+b2)*min(1,1/float(mean))+2e-15)
   no('label permutation overcounts threshold',z>.1 and abs(z-math.exp(-float(mean)*math.factorial(k)))>.25)
for x in ['genuine anchor clique lower is nonvacuous','distinct B collapses at v=m unlike Q','positive tree events are not independent edge probabilities','extra anchor without reciprocal loses one full power','connected clique is not product of all edge pressures','label permutation overcounts threshold']:ck('required adverse '+x,N[x]>0)
print(json.dumps({'status':'PASS','nchecks':sum(C.values()),'kernels':dict(C),'adverse':dict(N),'max_errors':errs,'native_mask_partition_controls':ex,'scope':'actual small Fix groups and original hard mask legality, arbitrary orbital weights/phases; exact Bernoulli pressure, graph and incidence finite tests, not the physical asymptotic proof'},sort_keys=True,indent=2))
