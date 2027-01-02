"""Finite diagnostics: true hyperbolic torus labels, odd-comb bare amplitudes and arbitrary orbit-constant weights. No finite replay certifies long-time transfer."""
import collections,itertools,math,json,numpy as np
from collections import Counter
C=Counter(); neg=Counter(); peak={}; dims=[]
def ck(name,test,n=1):
 if not bool(test):raise RuntimeError(name)
 C[name]+=n
def close(name,a,b,tol=3e-9):
 err=float(np.max(np.abs(np.asarray(a)-np.asarray(b)))); peak[name]=max(err,peak.get(name,0));ck(name,np.isfinite(err) and err<tol,int(np.size(np.broadcast_arrays(a,b)[0])))
def adv(name,passes):
 if passes: neg[name]+=1
L=np.array([[3,-4],[-2,3]],np.int64)
def roots(B):
 D=abs(int(B[0,0]*B[1,1]-B[0,1]*B[1,0])); adj=np.array([[B[1,1],-B[0,1]],[-B[1,0],B[0,0]]]); seen={(0,0):(0,0)}; q=collections.deque(seen)
 while q:
  x=q.popleft(); k=seen[x]
  for i in [0,1]:
   y=((x[0]+int(adj[0,i]))%D,(x[1]+int(adj[1,i]))%D)
   if y not in seen:seen[y]=(k[0]+(i==0),k[1]+(i==1));q.append(y)
 ck('periodic group determinant',len(seen)==D); return D,np.array(list(seen)),np.array(list(seen.values()))
rng=np.random.default_rng(12801)
for m in range(1,6):
 B=np.linalg.matrix_power(L,m)-np.eye(2,dtype=np.int64);D,G,_=roots(B);_,_,dual=roots(B.T); I={tuple(x):i for i,x in enumerate(G)}; tot=np.arange(D); rot=tot.copy(); shifts=[]
 for a in range(m):shifts.append(rot.copy());rot=np.array([I[tuple(x)] for x in G[rot]@L.T%D]);
 ck('period closure',np.array_equal(rot,tot),D); center=lambda y:np.where(2*(y%D)>=D,(y%D)-D,y%D); c=center(G); cuts=(center(G@L.T)!=c@L.T).any(axis=1); dig=np.array([~cuts[s] for s in shifts]); per=np.array([next(j for j in range(1,m+1) if shifts[j%m][i]==i) for i in tot]);
 for u in range(1,m+1):
  ep=((2*(c@np.linalg.matrix_power(L,u).T)>=-D)&(2*(c@np.linalg.matrix_power(L,u).T)<D)).all(axis=1); ck('actual hard half-open endpoint',np.array_equal(ep,dig[:u].all(axis=0)),D);adv('upper tie changed',np.any(((np.abs(2*(c@np.linalg.matrix_power(L,u).T))<=D).all(axis=1))!=ep));
 if m>=4: continue
 d=np.array([[I[tuple((x-y)%D)] for y in G] for x in G]); F=np.exp(2j*np.pi*((dual@G.T)%D)/D);close('true-character unitarity',F.conj().T@F/D,np.eye(D)); Orb=np.zeros((D,D),bool)
 for s in shifts:Orb[tot,s]=True
 eq=per[:,None]==m; primitive=eq&eq.T; mix=(B@G.T).T//D; omega=mix[:,0]*G[:,1]-mix[:,1]*G[:,0]; pq=(mix[:,0]*mix[:,1])%2
 beta0=np.exp(1j*np.pi*41*((pq*D+omega)%(2*D))/D)/math.sqrt(D)
 for s in shifts:close('odd-comb orbit invariance',beta0[s],beta0)
 orbmin=np.min(shifts,axis=0); beta1=(1+.3*np.cos(np.arange(D)[orbmin]*1.7))*np.exp(2j*np.pi*np.mod(np.arange(D)[orbmin]**2+3*np.arange(D)[orbmin],31)/31);beta1/=np.linalg.norm(beta1)
 for u in range(1,m+1):
  # Axis 0 is start time; record every maximal true proper run, exact length, including wrapping starts.
  one=[[] for i in tot]
  for t in range(m):
   for i in tot:
    if dig[t,i] and not dig[t-1,i]:
     n=1
     while n<m and dig[(t+n)%m,i]: n+=1
     if n>=u:one[i].append((t,n))
  records={}; Cnt=np.zeros((D,D),int);mask=np.zeros((D,D),bool)
  for s in shifts:Cnt+=np.array([len(l) for l in one])[d[:,s]]
  mask=Cnt>0; A=~Orb&~(primitive&mask); conflict=(~A)|(~A.T);ori=np.any(A!=A.T); adv('orientation tie asymmetry',ori)
  W=sorted(set([0,D//4,D//3,2*D//3])); hit=np.zeros(D,bool); mult=np.zeros(D,int)
  for w in W:
   h=Orb[:,w]|mask[:,w];hit|=h;mult+=h
  ck('catalogue full-circle catches template',hit[W].all(),len(W));adv('union is not sum',np.any(mult!=hit));
  S=[]
  for i in np.flatnonzero(per==m):
   if all(not conflict[i,j] for j in S): S.append(i)
  if S:ck('exact conflict-free compression',np.array_equal(A[np.ix_(S,S)],~np.eye(len(S),dtype=bool)),len(S)**2)
  for b in (beta0,beta1):
   K=b[:,None]*b.conj()[None,:]*A; P=F@b; H=(K+K.conj().T)/2; R=F@K@F.conj().T; full=P[:,None]*P.conj()[None,:]; sampled=R@R.conj().T/D; rel=(F@K)@(F@K).conj().T
   close('one shared pin equals root-space relay',sampled,rel); close('closed two-link root identity',sampled[0,0],np.sum(np.abs(b)**2*np.abs(A.T@b)**2));delta=R-full; row=np.sqrt(np.mean(np.abs(delta)**2,axis=1));budget=row[:,None]*row[None,:]+np.abs(P[:,None])*row[None,:]+np.abs(P[None,:])*row[:,None];ck('uniform pinned CS envelope',np.all(abs(sampled-full)<=budget+1e-8),R.size)
   close('sign trace zero',np.trace(H),0);ev=np.linalg.eigvalsh(H);eps=np.linalg.norm(K-b[:,None]*b.conj()[None,:]);ck('trace yields hidden negative mass',-sum(ev[ev<0])+1e-8>=1-eps);ck('negative HS squared budget',np.sum(ev[ev<0]**2)<=eps**2+1e-8)
   if len(S)>1:
    mu=min(abs(b[S])**2);ck('negative inertia from clique',ev[len(S)-2]<=-mu+1e-9);hc=H[np.ix_(S,S)];close('signed clique form',hc,b[S,None]*b[S].conj()[None,:]-np.diag(abs(b[S])**2));adv('diagonal not relay diagonal',np.max(abs(np.diag(R)-np.diag(sampled)))>1e-4)
   imp=np.outer(b,b.conj()); pr=primitive&~Orb; summed=lambda mask:np.sum(imp*mask); complete=summed(A); Dv=summed(Orb);Bv=summed(pr&mask);close('whole R keeps proper distinct',complete,abs(sum(b))**2-Dv-Bv);adv('ignoring proper distinct fails',abs(summed(pr&~mask)-complete)>1e-6)
   # True masks, arbitrary phase code across both catalogue lists (not reducible to two test factors)
   pairs=[(i,j) for i in tot for j in tot] if m<3 else [tuple(rng.integers(D,size=2)) for _ in range(350)]
   for i,j in pairs:
    rs=tuple((a,t,le) for a,s in enumerate(shifts) for t,le in one[d[i,s[j]]]); J=(1 if (i+j)%2==0 else min(3,m)); observable=lambda T:(sum((a+2)*(le+3)+(t+1)**2 for a,t,le in T)**2+(17+len(T))*(int(mult[i])+4*int(mult[j])))%17-8 if hit[i] or hit[j] else 0
    if len(rs)>9:continue
    tr=0
    for k in range(min(J,len(rs))+1):
     for sub in itertools.combinations(rs,k):
      tr+=sum((-1)**(k-jj)*observable(ss) for jj in range(k+1) for ss in itertools.combinations(sub,jj))
    if len(rs)<=J:ck('three-register anchored interpolation identity',tr==observable(rs))
    else:ck('excess sum of real durations',sum(f[2] for f in rs)>J*u);adv('truncation cannot be global',tr!=observable(rs))
  dims.append({'m':m,'D':D,'u':u,'clique':len(S),'max_flags':int(Cnt.max()),'boundary_asymmetry':bool(ori)})
for k in ['upper tie changed','union is not sum','diagonal not relay diagonal','ignoring proper distinct fails','truncation cannot be global']:ck('required adverse '+k,neg[k]>0)
print(json.dumps({'status':'PASS','kernels':dict(C),'total':sum(C.values()),'negative_mutation_witnesses':dict(neg),'max_errors':peak,'geometries':dims,'scope':'exhaustive original carry labels and bare Gauss torus, arbitrary orbit-constant perturbation stress, not numerical evaluation of exponential Heisenberg-time W6 at nonzero tau'},sort_keys=True,indent=2))
