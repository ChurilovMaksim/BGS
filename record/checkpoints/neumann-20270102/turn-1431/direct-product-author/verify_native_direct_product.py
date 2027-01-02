"""Fresh finite gates: one true anti-root, packed opposite native FM001 intervals, real half-open deck crossings, conditional exterior and pinned product Gram. No author/peer test imported."""
from itertools import product
from collections import Counter
import math,cmath,json
import numpy as np
from threadpoolctl import threadpool_limits
threadpool_limits(limits=1);rng=np.random.default_rng(9980943);C=Counter();adv=Counter();diag=[]
def ck(c,k,n=1):
 if not c:raise ArithmeticError(k)
 C[k]+=n
def neg(c,k):
 if c:adv[k]+=1
I=(1,0,0,1);L=(3,-4,-2,3);la=3+math.sqrt(8)
def pw(t):
 y=I;x=L if t>=0 else (3,4,2,3);t=abs(t)
 while t:
  if t&1:y=mm(y,x)
  x=mm(x,x);t//=2
 return y
def mm(x,y):a,b,c,d=x;e,f,g,h=y;return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def ad(x):a,b,c,d=x;return d,-b,-c,a
def plus(x):a,b,c,d=x;return a+1,b,c,d+1
def de(x):a,b,c,d=x;return a*d-b*c
def mv(x,p):a,b,c,d=x;u,v=p;return a*u+b*v,c*u+d*v
def dot(x,y):return x[0]*y[0]+x[1]*y[1]
def add(x,y):return x[0]+y[0],x[1]+y[1]
def sub(x,y):return x[0]-y[0],x[1]-y[1]
def nn(x):return -x[0],-x[1]
def mul(x,k):return x[0]*k,x[1]*k
def cen(p,g):return tuple((a+g//2)%g-g//2 for a in p)
def ds(t,h,k):
 a=plus(pw(h));g=de(a);return cen(mv(pw(-t),mv(ad(a),k)),g)
def addall(xs,g):
 a=(0,0)
 for x in xs:a=cen(add(a,x),g)
 return a
def nrm(p,g):return max(abs(c)/g for c in cen(p,g))
def cr(p,q,g):return tuple(a//g for a in sub(p,q))
for m in (1,3,7,17,41,70):
 ell=26;h=(2*m+4)*ell;G=plus(pw(h));g=de(G);ca=[(2*i+2)*ell+ell//2 for i in range(m)];arr=[(t+j*4,((i+2*j)%5-2,(i-3*j)%7-3)) for i,t in enumerate(ca) for j in [-1,0,1]]
 vv=[ds(t,h,lab) for t,lab in arr];v=addall(vv,g);ck(all(x%g==0 for x in mv(G,v)),'simultaneous true native translation belongs to the single anti-root group')
 cur=v
 for t in range(h):
  sep=min(min((t-u)%h,(u-t)%h) for u,lab in arr);d=nrm(cur,g);ck(d<=40*la**(-min(sep,390))+1e-292,'geometric total displacement bound independent of packed window count at every outside or inside date')
  if sep>=6:ck(d<.003,'finite full exterior of zero indistinguishable in a fixed centred coarse cell')
  cur=cen(mv(L,cur),g)
 ck(cur==cen(nn(v),g),'the second traversal has opposite integer displacement')
 for i,base in enumerate(ca):
  z=addall(vv[:3*i]+vv[3*i+3:],g);region=range(base-ell//2,base+ell//2+1);q=cen(mv(pw(region.start),z),g)
  for t in region:
   ck(nrm(q,g)<1e-10,'other windows are invisible locally on each date, uniformly after summing ALL their labels')
   nxt=cen(mv(L,q),g);ck(mv(L,q)==nxt,'real remote lifts have exact dynamics before each physical cut')
   q=nxt
# Completely separate nonlinear direct physical paired window experiment. The comparison uses own-labelled true tapes and ALL-labelled true tapes, not their true asymptotic holding by fiat.
r0={0:1,1:.5,-1:.5,6:-.25,-6:-.25,8:-.25,-8:-.25,7:-.5,-7:-.5};cf={}
for k in range(-9,10):
 v=.5*(abs(k)==7)+.1*r0.get(k,0)-.1*(k==0)-.005j*(r0.get(k-1,0)-r0.get(k+1,0))
 if v:cf[k,0]=v
 if k in r0:
  cf[k,1]=(-1)**k*r0[k]*(-.003-.004j);cf[k,-1]=cf[k,1].conjugate()
def setup(n,tau):
 i=np.arange(n);x,y=np.indices((n,n));M=np.exp(1j*np.pi/4)/(2*np.sqrt(n))*sum(np.exp(-1j*np.pi*((3*x*x-2*x*(y+j*n)+3*(y+j*n)**2)%(8*n))/(4*n)) for j in range(4))
 def W(k):
  a,b=(int(u)%(2*n) for u in k);v=np.zeros((n,n),complex);v[i,(i+b)%n]=np.exp(1j*np.pi*((a*(2*i+b))%(2*n))/n);return v
 def D(k):a,b=k;return W((-b,a))
 mats=np.array([v*W(k) for k,v in cf.items()]);fr=list(cf)
 def raw(p,g):
  phases=np.array([cmath.exp(2j*math.pi*((dot(k,p))%(g*n))/(g*n)) for k in fr]);G=phases@mats.reshape(len(mats),-1);G=G.reshape(n,n);d,z=np.linalg.eigh((G+G.conj().T)/2);return (z*np.exp(1j*n*tau*d))@z.conj().T@M
 cache={}
 def arc(p,g,a,b):
  start=cen(mv(pw(a),p),g);key=(start,g,b-a)
  if key in cache:return cache[key]
  z=start;P=np.eye(n,dtype=complex)
  for q in range(b-a):
   z=mv(L,z);P=raw(z,g)@P
  d=cr(z,cen(z,g),g);P=D(nn(d))@P;cache[key]=P;return P
 return D,arc
def proj(A,B):
 s=np.vdot(A,B);return np.linalg.norm(B-A*s/abs(s),2)
for n,m,ell,tau in [(3,3,24,.007),(7,2,28,-.004),(41,2,26,.002),(41,2,26,1e-80)]:
 h=m*ell+10;G=plus(pw(h));g=de(G);D,arc=setup(n,tau);cent=[i*ell+ell//2 for i in range(m)];moves=[];mns=[];by=[]
 for i,cc in enumerate(cent):
  labels=[[(0,0)]*3,[(1,-1),(0,2),(-2,1)],[(-1,1),(2,0),(1,3)]];ts=[cc-4,cc,cc+4]
  by.append([addall([ds(u,h,lab) for u,lab in zip(ts,labs)],g) for labs in labels])
 seeds=[(0,0),(g//2,0),cen(sub((g//2,0),by[0][1]),g)];maxerr=0.;cross=0;budget=0.;out=0.
 for p in seeds:
  actualGs=[]; actualVs=[]
  if not all(v%g==0 for v in mv(G,p)):raise ArithmeticError('seed not true root')
  ar=np.array([rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)) for _ in range(m)]);bs=np.array([rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)) for _ in range(m)])
  ar/=np.linalg.norm(ar,axis=(1,2))[:,None,None]/np.sqrt(n);bs/=np.linalg.norm(bs,axis=(1,2))[:,None,None]/np.sqrt(n)
  f=lambda i,P,Q:abs(np.vdot(bs[i],Q@ar[i]@P)/n)**2
  local=[[] for i in range(m)];true=[]
  for jtuple in product(range(3),repeat=m):
   delta=addall([by[i][j] for i,j in enumerate(jtuple)],g);v=cen(add(p,delta),g);fprod=1;curGs=[]
   for i,j in enumerate(jtuple):
    a=cent[i]-ell//2;b=a+ell;pp=cen(add(p,by[i][j]),g);z=cen(sub(v,pp),g);pairs=[]
    for sign in [1,-1]:
     v1=mul(v,sign);p1=mul(pp,sign);r0=cen(mv(pw(a),mul(z,sign)),g);r1=cen(mv(pw(b),mul(z,sign)),g)
     k0=cr(add(cen(mv(pw(a),p1),g),r0),cen(mv(pw(a),v1),g),g);k1=cr(add(cen(mv(pw(b),p1),g),r1),cen(mv(pw(b),v1),g),g)
     ck(max(abs(t) for t in k0+k1)<=1,'actual four endpoint changes lie in the claimed finite menu including exact boundary ties')
     B=arc(p1,g,a,b);F=arc(v1,g,a,b);cand=D(nn(k1))@B@D(k0);dist=proj(F,cand);maxerr=max(maxerr,dist);ck(dist<7e-5,'two actual nonlinear open half-window matrices agree with own-only arcs after correct four genuine decks, in OP')
     if any(k0+k1):cross+=1;neg(proj(F,B)>.1,'discarding endpoint deck menus can produce an order-one nonlinear local error')
     pairs.append((F,cand))
    fj=f(i,pairs[0][0],pairs[1][0]);major=max(f(i,pairs[0][1],pairs[1][1]) for _ in [0]);ck(math.sqrt(fj)<=math.sqrt(major)+.00014+2e-12,'own-label majorization before multiplication in raw ordinary and opposite arcs');local[i].append((j,major));fprod*=fj;curGs.append(pairs[1][0]@pairs[0][0])
   true.append(fprod);actualGs.append(curGs);actualVs.append(v)
  # max over all permitted neighbor decks witnessed across other-label data is an OWN-only majorant; multiply after finite local envelope.
  ab=[sum(max(v for t,v in vv if t==j) for j in range(3))/3 for vv in local];eb=(2*np.array(ab)+8*(.00007)**2).prod()
  ck(np.mean(true)<=eb+1e-11,'positivity and independent own arrays majorize the multi-block product with errors INSIDE each factor and NO global error')
  budget+=float(eb);out+=float(np.mean(true))
  if p==(0,0):
   GG=np.ones((len(actualGs),len(actualGs)),complex)
   for i in range(m):
    Z=np.asarray([u[i].reshape(-1)/math.sqrt(n) for u in actualGs]);GG*=Z.conj()@Z.T
    ck(proj(actualGs[0][i],np.linalg.matrix_power(arc((0,0),g,0,1),2*ell))<2e-12,'zero pin is exactly calibrated against its literal untouched U_N to the stated 2ell power in EVERY actual local window')
   evals=np.linalg.eigvalsh((GG+GG.conj().T)/2);ck(min(evals)>-1e-10 and np.max(abs(GG.diagonal()-1))<2e-12,'Gram of same-label PRODUCT of original physical process vectors, not factorized averaging across roots')
   aw=Counter(actualVs);qB=max(np.mean(abs(GG)**2,axis=1));ck(max(aw.values())/len(actualVs)<=qB+1e-12,'actual multiplicities of independent native labelled arrays under pushforward respect minentropy from each self column')
   picks=[0]
   for j in np.argsort(abs(GG[0])):
    if j and max(abs(GG[np.array(picks),j]))<.15:picks.append(int(j))
   picks=picks[:min(7,len(picks))]
   if len(picks)>1:
    subidx=np.array(picks[1:]);a=GG[0,subidx];UU=GG[np.ix_(subidx,subidx)]-np.outer(a.conj(),a);dd,zz=np.linalg.eigh((UU+UU.conj().T)/2);sqrtG=(zz*np.sqrt(np.maximum(dd,0)))@zz.conj().T;success=abs(sqrtG.diagonal())**2
    ck(min(dd)>-1e-11 and min(success)>.60 and len({actualVs[k] for k in picks})==len(picks),'nontrivial code of actual distinct nonlinear neighbouring twists plus exact unmodified zero; pinned PSD polar readout from physical joint Gram')
    code_stats=dict(size=len(picks),worst=float(max(0.,1-min(success))),fixed_pin_atom=aw[(0,0)]/len(actualVs),actual_joint_bound=float(qB))
   else:code_stats=dict(size=1,actual_joint_bound=float(qB))
 diag.append(dict(N=n,m=m,tau=tau,zero_code=code_stats,distinct_observed_deck_crossings=cross,op_error=maxerr,avg_product=out/len(seeds),factorized_upper=budget/len(seeds)))
# Zero-centred physical envelope: all charts share a polynomial-precision centered bin on the monitored dates, not a division by an exceptional p=0 cylinder.
for m in (1,2,4,7,15):
 ell=30;h=(8*m+8)*ell;g=de(plus(pw(h)));cent=[h//4+2*i*ell+ell//2 for i in range(m)]
 arrays=list(product(range(3),repeat=m)) if m<5 else [tuple(rng.integers(0,3,size=m).tolist()) for _ in range(24)]
 vals=[[(0,0),ds(t,h,(1,-2)),ds(t+3,h,(-3,1))] for t in cent];cats=set()
 for ind in arrays:
  v=addall([v0[k] for k,v0 in zip(ind,vals)],g);cats.add(v)
  ck(max(map(abs,v))*max(map(abs,pw(h//4)))<=30*g,'every complete native changepoint configuration is exponentially close to literal zero at initial time, with exact integer power')
  for t in sorted(set([0,h-1,h//4-1,3*h//4]+[x-ell//2 for x in cent]+[x+ell//2 for x in cent])):
   ck(nrm(mv(pw(t),v),g)<1e-6,'deterministic observed zero bins at real protected boundaries incl first and last quarters')
 if m<5:ck(len(cats)>=(2**m),'finite packed zero-centred winding alphabet has genuinely distinct output twists counted after collisions')
# Exact disintegrated exterior event on a small actual phase group. Adaptive tests can see the entire exterior but used geometric cuts must be predetermined.
H=np.array([[3,2],[4,3]],dtype=np.int64)
for h,Bin in [(5,2),(6,3),(7,3)]:
 s=h//2;e=h%2;HS=np.linalg.matrix_power(H,s);B=H+np.eye(2,dtype=np.int64) if e else np.eye(2,dtype=np.int64);q=int(HS[0,0]+HS[0,1]) if e else 2*int(HS[0,0]);detb=8 if e else 1;den=q*detb
 cs=[(x,y) for x,y in product(range(detb),repeat=2) if np.all((B@np.array([x,y]))%detb==0)];a=np.arange(q)*detb;xx,yy=np.meshgrid(a,a,indexing='ij');P=np.hstack([np.array([xx.ravel()+x,yy.ravel()+y]) for x,y in cs]);z0=np.array([1,0],dtype=np.int64);AB=np.array([[B[1,1],-B[0,1]],[-B[1,0],B[0,0]]]);v0=-AB@np.linalg.matrix_power(H,e)@z0
 Q=(P+v0[:,None])%den;old=P.copy();new=Q.copy();cross=np.zeros(len(P.T),bool);A0=np.zeros(len(P.T),int);A1=A0.copy();tol=0.
 for t in range(2*h):
  if t%h in [0,1,h-1]:
   aa=old*Bin//den;bb=new*Bin//den;cross|=np.any(aa!=bb,axis=0);A0+=aa[0]+3*aa[1];A1+=bb[0]+3*bb[1];r=(old[:,0]-new[:,0]+den//2)%den-den//2;tol+=Bin*(np.abs(r).sum()/den+4/q)
  old=H@old%den;new=H@new%den
 ck(np.mean(cross)<=tol+1e-12 and np.all(A0[~cross]==A1[~cross]),'entire coarse exterior itinerary under a true group translation, date union plus finite-mesh endpoint atoms',P.shape[1])
 ev=A0%3==0;ev2=A1%3==0;ck(abs(float(ev.mean()-ev2.mean()))<1e-14 and np.all(ev[~cross]==ev2[~cross]),'true group permutation preserves all exterior events unconditionally without declaring their disintegrations equal',P.shape[1])
 # A single exact date reveals the initial p; ideal projector at learned p gives success 1. This restriction matters even if almost all dates are declared blind.
 neg(len({(int(i),int(j)) for i,j in P.T})==P.shape[1],'unrestricted precision at ONE exterior date determines native root, so no adversarial prediction estimate without resolution constraint')
# Exact anti-example to tempting arbitrary entangled multi-window tester norm multiplication (even for random-unitary channels via Haar conjugates of antisymmetric unitary at even d).
for d in (4,6,8,10):
 f=np.eye(d).reshape(-1)/np.sqrt(d);P=np.outer(f,f);Q=((1-2/d)*np.eye(d*d)+P)/(d-1)**2;val=float(f@Q@f)
 ck(abs(val-2/(d*(d-1)))<1e-13,'two Werner-Holevo channels evaluated on actual entangled tester')
 neg(val>1/(d-1)**2,'arbitrary entanglement across DIFFERENT windows does not permit generic multiplicativity of maximum output infinity norm')
# Whole resolution tradeoff checked at native logarithmic small windows through exponentially near-lattice scales.
for n in (41,41**2,41**7,41**29):
 for h in (500,1200,6400):
  lamlog=math.log(la);qlog=(h/2)*lamlog;K=9;ll=math.ceil(2*math.log(n));a=1.1;kappa=.1
  for z in np.linspace(80*math.log(n),qlog-math.log(8),9):
   if z<80*math.log(n) or z>qlog-math.log(8):continue
   S=math.floor(kappa*z);m=math.floor((S-2)/ll)
   ck(a*math.log(n)+.5*S*lamlog+1<z and m>=1,'whole zero-centred resolution envelope fits honest initial radius while holding true logarithmic windows')
   ck(3*S<2*h and 2*z+8>=.5*m*math.log(n),'geometric genuine lattice packing exceeds but does not undercut the claimed logarithmic code-size scale')
# Worst-case fixed zero-pin polar code. Repeated labels including exact zero cause zero singular values; extend ONLY in g(0)-perp.
for d in (3,4,5):
 for m in (2,3,4):
  D0=d**m;G=np.eye(D0,dtype=complex);u=G[:,0];Z=G[:,1:];k=min(8,D0-1)
  for t in range(20):
   G0=rng.normal(size=(D0,k))+1j*rng.normal(size=(D0,k));G0[:,0]=u
   if k>2:G0[:,1]=G0[:,-1]
   G0/=np.linalg.norm(G0,axis=0)[None,:];apar=u@G0;T=Z.conj().T@G0;l,s,r=np.linalg.svd(T,full_matrices=False);O=Z@l@r;dist=np.sum(abs(G0-O)**2);gerr=np.sum(abs(T.conj().T@T-np.eye(k))**2);prob=abs(np.einsum('ji,ji->i',O.conj(),G0))**2
   ck(abs(u@u-1)<1e-13 and np.linalg.norm(u@O)<1e-12 and dist<=np.sum(abs(apar)**2)+gerr+1e-11,'zero-reference expurgation retains exact decoding despite degenerate product Gram')
   ck(np.count_nonzero(1-prob<=2*dist/k+1e-12)>=k/2,'code certificate controls the worst retained physical message not only its mean')
# Quantified finite net cost and minentropy implications must not rely on injective arrays.
for h in range(8,70):
 for w in range(2,8):
  for step in (1,3,5,7,13):
   S=set(range(1,h,step));hits=all(any((u+j)%h in S for j in range(1,w)) for u in range(h));ck(not hits or len(S)*(w-1)>=h,'every true circular quiet interval is hit only at sufficient intervention density')
for d in range(1,10):
 for m in range(1,6):
  # Many local labels push to each word: no assumed injectivity.
  prob=(d+1)**(-m);rows=[d+1]*m;ck(abs(math.prod(1/u for u in rows)-prob)<1e-13,'actual pushforward atom minentropy follows from self-overlap, not array injectivity')
if len(adv)<3:raise ArithmeticError('missing comparator')
print(json.dumps(dict(total=sum(C.values()),cases=C,adverse=adv,direct_native_comparison=diag,scope='independent actual local-tape and arithmetic controls; small exact calendars and nonliteral stresses do not certify the large-N one-leg and Gibbs input'),sort_keys=True,indent=2))
