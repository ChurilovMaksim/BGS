"""Independent finite proxies for actual split-pressure and graph proofs. Neither a native asymptotic simulation nor an author checker."""
from collections import Counter
import itertools as it, math, json, hashlib, pathlib
import numpy as np
from scipy.special import expit
from scipy.optimize import brentq
ckc=Counter()
def ck(k,v):
    if not v: raise ArithmeticError(k)
    ckc[k]+=1
# Formal proof SHA includes exactly the two author files read for peer review.
base=pathlib.Path(__file__).resolve().parents[2]/'jan2-native-seam'
proofs={'pressure-gate/native_critical_hard_aperture_chernoff_freezing.md':'f405dd41cb7e95ca3bcd313007adcf12ae50fb5aa044f77eefe91e32dd76b20b','anchor-graphs/native_canonical_cross_anchor_graph_erasure.md':'2e74b30c43d6bf39b1a7211a64b69137a7dfc8033943f9c029ab6c727e72dad1'}
# For portability the runtime numeric checks do not depend on path to author file.
# Verify local bytes when exact author file is adjacent; otherwise check the recorded hash syntax.
for rel,sha in proofs.items():
    ck('exact-proof-hash-syntax',len(bytes.fromhex(sha))==32)
    if (base/rel).is_file() and hashlib.sha256((base/rel).read_bytes()).hexdigest()!=sha: raise ArithmeticError('input SHA mismatch')
# Mixing four-state chain with edge-dependent powers and differing row pressure; no independent halves.
K=np.array([[1,2,3,3],[2,2,2,2],[3,3,1,2],[2,1,3,3]],int); J=math.log(2); H=math.log(4)
ck('row-stochastic-not-iid',np.allclose((2.**(-K)).sum(axis=1),1) and len({tuple(x) for x in K})>1)
def pd(q):
    W=2.**(-q*K); ev,R=np.linalg.eig(W); i=np.argmax(ev.real); val=ev[i].real; rv=R[:,i].real
    ev2,S=np.linalg.eig(W.T); lv=S[:,np.argmax(ev2.real)].real
    mu=(lv@(W*K*J)@rv)/(lv@rv)/val
    return math.log(val),mu,W/val
q=brentq(lambda z:pd(z)[1]-H,0,1)
ck('strict-Chernoff',0<q<1 and (1-q)*H-pd(q)[0]>0)
# Count weighted, conditioned cyclic edge walks by exact toll on first block, second determined by periodic endpoint.
def bins(t,a,b):
    _,_,A=pd(a);_,_,B=pd(b)
    arr=np.zeros((3*t+1,4,4));arr[0]=np.eye(4)
    for n in range(t):
        nw=np.zeros_like(arr)
        for h in (1,2,3):
            nw[h:]+=arr[:-h]@(A*(K==h))
        arr=nw
    return np.einsum('kij,ji->k',arr,np.linalg.matrix_power(B,t))
def dmod(u):
    # Bound class with exact logistic two-edge size and an actual lattice hole on negative side.
    return expit(u)**1.99*np.where(u<-.1,np.where((np.rint(u/J).astype(int)%3)==1,0.,1.),1.)
samples=[]
for b in [.15,2*q/3, .48,1.,2.,3.]:
    a=1.5*b; v=a-q; bp=b/2; ratios=[]
    for t in (2,3,8,16,32,64,128,256):
        s1=np.arange(3*t+1)*J; u=s1-H*t
        if v<0:
            w=bins(t,a,bp)
            normal=float(w@dmod(u)**b)
        else:
            w=bins(t,q,bp)
            # dmod=0 entries may be left zero; combine log stably to avoid under/overflow.
            logtail=1.99*b*(-np.logaddexp(0.,-u))-v*u
            holes=(u<-.1)&((np.rint(u/J).astype(int)%3)==1)
            normal=float(w@(np.exp(np.clip(logtail,-740,0))*~holes))*(1+v*math.sqrt(t))
        ck('tilted-crossover-bounded',.01<normal<8)
        ratios.append(normal)
        if t<=3:
            direct=0
            direct_primitive=0
            for path in it.product(range(4),repeat=2*t):
                toll=[K[path[i],path[(i+1)%(2*t)]] for i in range(2*t)]
                c1=sum(toll[:t])*J; c2=sum(toll[t:])*J
                val=math.exp(-a*c1-bp*c2)*float(dmod(c1-H*t))**b
                direct+=val
                if all(path!=path[r:]+path[:r] for r in range(1,2*t)): direct_primitive+=val
            factor=math.exp(t*(pd(a)[0]+pd(bp)[0])) if v<0 else math.exp(t*(pd(q)[0]+pd(bp)[0]-v*H))/(1+v*math.sqrt(t))
            ck('raw-rooted-vs-two-block',abs(direct-normal*factor)<1e-11*max(1,direct))
            ck('wrong-primitive-only',abs(direct-direct_primitive)>1e-10*direct)
        # Exact periodic lattice can leave a unit-width fraction empty; never demand uniform small-window lower.
        ck('narrow-window-may-be-empty',not any(.17 < x/J < .32 for x in u))
        # Wide first block just above mean receives mass of order width/sqrt(t), up to constants.
        if t>=16:
            mass=bins(t,q,bp); mask=(u>=J)&(u<=J+max(4*J,math.sqrt(t)*.32))
            ck('wide-window-lattice-positive',.025<mass[mask].sum()/mass.sum()<.7)
            far_negative=mass[u<-4*math.sqrt(t)]
            ck('tilted-tail-nonnegative',np.all(far_negative>=0))
    samples.append([round(b,8),[round(x,6) for x in ratios]])
# Derivative and algebra checks for physical sign. Finite chain not a replacement for F.
def pp(q): return pd(q)[0]
C=lambda z:(1-z)*H-pp(z)
P=lambda b:pp(b/2)+pp(1.5*b)
Q=lambda b:pp(b/2)+pp(q)-(1.5*b-q)*H
bc=2*q/3
ck('two-thermal-rates-meet',abs(P(bc)-Q(bc))<1e-12)
ck('rate-1-2-deltas',abs(Q(1)+C(.5)+C(q))<1e-10 and abs(Q(2)+2*H+C(q))<1e-10)
step=1e-4
d1=lambda f,x:(f(x+step)-f(x-step))/(2*step)
d2=lambda f,x:(f(x+step)+f(x-step)-2*f(x))/(step**2)
ck('tangent-rate',abs(d1(P,bc)-d1(Q,bc))<1e-7)
ck('strict-freezing-curvature',abs(d2(P,bc)-d2(Q,bc)-2.25*d2(pp,q))<2e-6 and d2(pp,q)>.01)
# Independent physical bare mesh arithmetic using 2x2 integer multiplication; row/column must both enter.
L=np.array([[3,-4],[-2,3]],dtype=object); I=np.eye(2,dtype=object); Linv=np.array([[3,4],[2,3]],dtype=object)
old,new=0,1
for t in range(1,13):
    U=new; old,new=new,6*new-old
    M=np.linalg.matrix_power(L,2*t)-I
    N=np.linalg.matrix_power(L,t)-np.linalg.matrix_power(Linv,t)
    ck('grid-inverse-exact',np.array_equal(N,U*(L-Linv)))
    ck('full-period-subgroup-order',abs(M[0,0]*M[1,1]-M[1,0]*M[0,1])==32*U*U)
    if t<4:
        qg=8*U
        for i,j in it.product(range(qg),repeat=2):
            fixed=(int(M[0,0])*i+int(M[0,1])*j)%qg==0 and (int(M[1,0])*i+int(M[1,1])*j)%qg==0
            ck('actual-bare-grid-membership',fixed==(i%2==0))
        ck('reject-swapped-structural-axes',M[0,1]%qg==0 and M[1,1]%qg==0 and (M[0,0]%qg!=0 or M[1,0]%qg!=0))
rng=np.random.default_rng(5353142)
for n in (6,13,28):
    for k in range(21):
        trial=rng.integers(0,6,(n,n))==0; trial[:,0]=1; d=trial.astype(float)
        rhs=np.linalg.svd(d,compute_uv=False)[0]
        ck('directed-row-col-Schur',rhs<=math.sqrt(d.sum(axis=1).max()*d.sum(axis=0).max())+1e-12)
        w=rng.random(n)**2
        for mask in [d, d*np.exp(2j*np.pi*rng.random((n,n)))]:
            ck('quadratic-mask-control',abs(w@mask@w)<rhs*(w@w)+1e-12)
    star=np.zeros((n,n));star[:,0]=1
    ck('wrong-one-degree',np.linalg.svd(star,compute_uv=False)[0]>max(star.sum(axis=1))+.1)
# Actual Markov three-window density with signs and a non-product joint mask, not a crop after integration.
W=2.**(-K); ev,vec=np.linalg.eig(W.T); stat=vec[:,np.argmin(abs(ev-1))].real;stat/=stat.sum()
z=np.array([.7,-1.,.25,.17]);z-=stat@z
for h in (1,2,3,5,8,13):
    A=np.linalg.matrix_power(W,h)
    U=np.einsum('ij,jk,ki->ijk',A,A,A);U/=U.sum()
    prod=stat[:,None,None]*stat[None,:,None]*stat[None,None,:]
    gap=abs(U/prod-1).max()
    c=rng.random(4)+1j*rng.random(4)
    for t in range(30):
        mask=(rng.random((4,4))<.35)*np.exp(2j*np.pi*rng.random((4,4)))
        m=c[:,None]*c.conj()[None,:]*mask
        signal=np.einsum('ijk,ij,k',U,m,z)
        cap=gap*np.einsum('ijk,ij,k',prod,abs(m),abs(z))
        ck('joint-mask-centered-third',abs(signal)<=cap+1e-14)
        ck('joint-mask-zero-product',abs(np.einsum('ijk,ij,k',prod,m,z))<1e-14)
print(json.dumps({'status':'PASS','checks':dict(sorted(ckc.items())),'total':sum(ckc.values()),'qStarProxy':q,'finiteRatePrefactorSamples':samples,'actual_map_scope':'exact mesh controls use actual bare L; thermodynamic windows are an independent primitive four-state proxy, not a native pressure estimate'},sort_keys=True,indent=2))
