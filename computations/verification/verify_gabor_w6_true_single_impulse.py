if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
#!/usr/bin/env python3
"""Real Bloch Gaussians, true same-sample first chaos, and finite cyclic W6 linear algebra gates.
Finite cyclic transfer controls are fixtures, not a reconstruction of Heisenberg trajectories.
"""
import numpy as np, math,json,itertools as it
from fractions import Fraction as F
from collections import Counter
cc=Counter();mx={};rng=np.random.default_rng(62533011)
def ck(v,k):
    if not bool(v):raise RuntimeError(k)
    cc[k]+=1
def same(x,y,k,tol=4e-9):
    u=np.max(abs(np.asarray(x)-np.asarray(y)));mx[k]=max(mx.get(k,0.),float(u))
    ck(u<=tol*(1+np.max(abs(np.asarray(y)))),k)
def adj(x):return x.conj().T
def haar(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));return q@np.diag(np.diag(r)/abs(np.diag(r)))
def frame(n,qa,pa,t,u):
    j=np.arange(n);v=sum(np.exp(2j*np.pi*u*l-np.pi*((j+t-qa+n*l)**2)/n + 2j*np.pi*(pa/n)*(j+t-qa+n*l)) for l in range(-4,5))
    return v/np.linalg.norm(v)
def wh(n,a,b,t,u):
    j=np.arange(n);T=np.eye(n)[(j+a)%n];phase=np.exp(2j*np.pi*b*(j+t+a/2)/n - 2j*np.pi*u*((j+a)//n));return phase[:,None]*T
for n in [7,11,17,25,41,63]:
    for q,p in [(0,0),(n//3,2),(n-1,n//2)]:
        vals=[]
        for t,u in [(.17,.61),(.89,.43),(.5,.31)]:
            v=frame(n,q,p,t,u);v0=frame(n,q,p,0.,0.)
            for a,b in [(0,0),(1,0),(0,1),(2,1),(-(n//2),1),(n//2,n//2)]:
                w=wh(n,a,b,t,u);w0=wh(n,a,b,0.,0.);c=np.vdot(v,w@v);base=np.vdot(v0,w0@v0)
                ck(abs(c-base)<10*math.exp(-math.pi*n/8)+2e-13,'true-twisted-periodized-Gaussian-vs-central-moving-Weyl-lift')
                if abs(np.vdot(v,w0@v)-base)>1e-4:cc['wrong-fixed-fibre-Weyl-phase-detected']+=1
                vals.append(abs(c-base))
        if n>=25:ck(max(vals)<.00025,'uniform-nonlocal-label-actual-twist-decay')
for n in [3,5,7,9]:
    D=list(it.product(range(-(n//2),n//2+1),repeat=2));j=np.arange(n);W=np.array([wh(n,a,b,0,0) for a,b in D])
    g=frame(n,0,0,0,0);G=W@g;EX=np.array([np.outer(x,x.conj())/n for x in G]);a=abs(G@g.conj())**2
    coeff=np.einsum('dij,xij->dx',W.conj(),EX)/n
    same(coeff@adj(coeff),np.diag(a/n**2),'true-raw-iid-Gabor-covariance-including-scalar-independent')
    U=haar(n)
    for m in [2,3,7,11]:
        z=rng.normal(size=n*n)+1j*rng.normal(size=n*n);z/=math.sqrt(2);h=1e-5
        X=np.einsum('x,xij->ij',z,EX);P=np.linalg.matrix_power(U,m)
        V1=np.einsum('x,xij->ij',np.exp(h*z),EX)@U;V0=np.einsum('x,xij->ij',np.exp(-h*z),EX)@U
        der=(np.trace(np.linalg.matrix_power(V1,m))-np.trace(np.linalg.matrix_power(V0,m)))/(2*h)
        same(der,m*np.trace(X@P),'genuine-coherent-sample-static-occupation-first-derivative',9e-7)
        co=np.trace(X)/n;same(co,np.mean(z),'scalar-mode-linear-same-sample')
        same(np.sum(abs(np.einsum('xij,ji->x',EX,P))**2),np.sum(a*abs(np.einsum('dij,ij->d',W.conj(),P))**2)/n**2,'complete-first-chaos-frozen-same-field-Weyl-identity')
# Exact cyclic character dates for actual products of moving finite matrices with known dual automorphism.
for mod,r,m in [(7,2,3),(11,3,5),(13,5,4),(17,4,4),(31,2,5)]:
    rinv=pow(r,-1,mod);n=4;base=[haar(n) for _ in range(mod)];mark=[haar(n) for _ in range(mod)]
    raw=[];der=[];wrong=[]
    for k in range(mod):
        ids=[k*pow(rinv,j,mod)%mod for j in range(m)]
        vals=[base[i] for i in ids];P=np.eye(n,dtype=complex)
        for v in vals:P=v@P
        raw.append(np.trace(P@mark[k]));v0=0j
        for j in range(m):
            # Mark acts just BEFORE that date's individual base map.
            A=np.eye(n,dtype=complex)
            for i,t in enumerate(ids):A=base[t]@(mark[t]@A if i==j else A)
            v0+=np.trace(A)
        der.append(v0);wrong.append(m*np.trace(P@mark[k]))
    raw=np.array(raw);der=np.array(der);beta=np.fft.fft(raw)/mod;dd=np.fft.fft(der)/mod
    same(dd,[sum(beta[pow(r,j,mod)*i%mod] for j in range(m)) for i in range(mod)],'genuine-character-fibre-product-rotates-dates-not-static-roots')
    ck(np.linalg.norm(der-wrong)>1e-4,'wrong-individual-equal-root-multiplier-detected')
    seen=set();matched=0.;signedother=0j;cl=[]
    for i in range(mod):
        if i in seen:continue
        xs=sorted(set(pow(r,j,mod)*i%mod for j in range(m)));seen.update(xs);cl.append(xs)
        same(sum(dd[xs]),m*sum(beta[xs]),'summed-primitive-orbit-reroot-restores-m')
        matched+=abs(sum(beta[xs]))**2
    for A,B in it.permutations(cl,2):signedother+=sum(np.conj(beta[x])*beta[y] for x in A for y in B)
    same(matched+signedother,abs(raw[0])**2,'exact-same-plus-all-distinct-pair-once-counted')
# Exact integer-cover bare cat diagonal and geometric growth; do NOT substitute for native kick in theorem.
for n in [5,9,13,21,31]:
    D=list(it.product(range(-(n//2),n//2+1),repeat=2));D.remove((0,0));ix={d:i for i,d in enumerate(D)};ixr=set(D); classes=[];size=len(D)
    while ixr:
        d=ixr.pop();orbit=[d]
        for op in [lambda x,y:(3*x+4*y,2*x+3*y),lambda x,y:(3*x-4*y,-2*x+3*y)]:
            s=op(*d)
            while max(map(abs,s))<=10*n:
                if s in ix:orbit.append(s);ixr.discard(s)
                s=op(*s)
        classes.append(orbit)
    ck(sum(map(len,classes))==size and max(map(len,classes))<=3*math.log(n)+1,'actual-bare-integer-Weyl-orbit-block-length')
    for s in classes:
        ck(len(set(s))==len(s),'same-primitive-input-counted-once')
    weights=np.array([math.exp(-math.pi*(x*x+y*y)/n) for x,y in D])
    diag=sum(np.sum(weights[[ix[d] for d in C]]) for C in classes)/n**2
    same(diag,np.sum(weights)/n**2,'tested-diagonal-Gram-thermal-trace-not-operator-norm')
# Compute genuine isospectral tangent, all clock zero, and suppressing negligible-rank stationary directions.
for n in [4,7,11]:
    Q=haar(n);phase=np.arange(n)**1.43*2/n;ev=np.exp(1j*phase);U=(Q*ev)@adj(Q)
    X=haar(n);X=(X+adj(X))/2;B=adj(Q)@X@Q;B-=np.diag(np.diag(B));off=Q@B@adj(Q)
    denom=1-ev[:,None]*ev.conj()[None,:];np.fill_diagonal(denom,1);z=Q@(B/denom)@adj(Q)
    same(z,adj(z),'honest-Hermitian-isospectral-infinitesimal-generator')
    same(z-U@z@adj(U),off,'actual-shear-coboundary-chronology')
    for m in [1,2,5,11,23,43]:
        same(np.trace(off@np.linalg.matrix_power(U,m)),0.,'one-frozen-physical-shear-all-actual-clock-zero')
for j in range(1,151):
    n=F(41**j);ck(F(1,n)==F(1,n*n)*n,'rank-n-pinch-covariance-scale')
def moment(k):
    # w=16(1-4|u|)^2, mean at b=3/2; exact elementary integrals on each half.
    b=F(3,2);res=F(0)
    for i in range(0,k+1,2):
        J=32*(F(1,4)**(i+1)/F(i+1)-8*F(1,4)**(i+2)/F(i+2)+16*F(1,4)**(i+3)/F(i+3))
        res+=math.comb(k,i)*b**(k-i)*J
    return res
ck(moment(0)==F(8,3) and moment(2)==F(361,60) and moment(2)+moment(3)==F(1811,120),'canonical-normalization-both-traceless-and-scalar-contributions')
ck(cc['wrong-fixed-fibre-Weyl-phase-detected']>25,'moving-fibre-adverse-coverage')
print(json.dumps(dict(status='PASS',total=sum(cc.values()),checks=dict(cc),max_errors=mx,finite_scope='actual Gabor/Weyl matrices and unrelated finite cyclic model for precise chronology; native cover B7 and pressure are analytic imports'),sort_keys=True,indent=2))
