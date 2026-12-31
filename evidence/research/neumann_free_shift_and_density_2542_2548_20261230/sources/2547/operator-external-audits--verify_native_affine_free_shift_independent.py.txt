"""Finite mixed-end Fourier, multicolor cyclic & actual shifted conjugation controls; not asymptotic freeness."""
if not __debug__:raise RuntimeError('Run without -O/-OO/PYTHONOPTIMIZE.')
from collections import Counter
import itertools,json,numpy as np
rng=np.random.default_rng(11094270);C=Counter();E=Counter();neg=Counter()
def ck(k,x,t=1e-10):
    C[k]+=1;E[k]=max(E[k],float(abs(x)))
    if not abs(x)<=t:raise AssertionError((k,x,t))
def adj(a):return a.swapaxes(-1,-2).conj()
def tau(a):return np.trace(a,axis1=-2,axis2=-1)/a.shape[-1]
def haar(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);return q@np.diag(np.diag(r)/abs(np.diag(r)))
def part(n):
    z=[0]*n
    def rec(i,h):
        if i==n:
            if all(z.count(j)>=2 for j in range(h+1)):yield tuple(z)
            return
        for j in range(h+2):
            z[i]=j;yield from rec(i+1,max(h,j))
    yield from rec(1,0)
for n in (3,5,7,9):
   for z in part(n):
     k,i,j=min(((j-i)%n,i,j) for i in range(n) for j in range(n) if i!=j and z[i]==z[j])
     v=[(i+t)%n for t in range(1,k)]
     ck('odd cycles minimal interval independent',int(len(set(z[a] for a in v))<len(v) or z[i] in [z[a] for a in v]))
     cc=[next(t for t in range(n) if z[t]==z[k2] and t not in [i,*v,j]) for k2 in v]
     ck('odd cyclic compensation injective',int(len(set(cc))!=len(cc)))
for n in (3,5,7,9):
    raw=np.array(list(itertools.product(range(n),repeat=2))); ni=n*n; j=np.arange(n)
    ws=np.stack([np.roll(np.diag(np.exp(2j*np.pi*b*j/n)),a,axis=0) for a,b in raw])
    d=(raw+n//2)%n-n//2; phi=sum(np.exp(-np.pi*np.sum((d+n*np.array([u,v]))**2,axis=1)/(2*n)) for u,v in itertools.product(range(-5,6),repeat=2))
    chi=np.exp(2j*np.pi*(raw[:,None,1]*raw[None,:,0]-raw[:,None,0]*raw[None,:,1])/n)
    coeff=chi.conj()@phi/ni;ck('positive even Gaussian symplectic weights',max(0,-coeff.real.min(),np.abs(coeff.imag).max()))
    direct=lambda a,b:np.einsum('e,d,ed->',phi,phi,abs(np.einsum('eij,dij->ed',ws.conj(),a@ws@adj(b))/n)**2)/n
    base=haar(n)
    for it in range(12):
       a=haar(n);b=haar(n) if it%3 else adj(a)
       mixed=direct(a,b);qa=direct(a,a);qb=direct(b,b)
       ck('mixed equal-ended positive Cauchy',max(0,mixed-np.sqrt(qa*qb)))
       af=np.einsum('zij,wij->zw',ws.conj(),a@ws@adj(a));bf=np.einsum('zij,wij->zw',ws.conj(),b@ws@adj(b))
       four=coeff@(af*bf.conj())@coeff/n
       ck('mixed Gaussian Fourier explicit conjugations',four-mixed)
       W=ws[rng.integers(1,ni)]; B=adj(W)@a@W
       def sing(a,b):return abs(tau(adj(W)@a@W@adj(b)))**2
       neg['not true for arbitrary non-PD multiplier']+=int(sing(a,B)>np.sqrt(sing(a,a)*sing(B,B))+1e-6)
       # Three genuinely independent clocks and offsets with odd/even graph arcs, possible exact calendar collisions.
       for gap in (1,2,3,4,5):
          slopes=[0,3,-2,1,-1,2,0][:gap+1]
          offs=rng.integers(-5,6,size=len(slopes)); dates=np.array(slopes)*int(rng.integers(-3,4))+offs; date0=dates[0];V=[np.linalg.matrix_power(base,int(t-date0)) for t in dates]
          S=np.eye(n,dtype=complex);Dlist=[]
          for q in range(1,len(V)-1):
             ii=int(rng.integers(ni));Dlist.append(ii);S=S@V[q]@ws[ii]@adj(V[q])
          if gap==2:
             B=V[1]@adj(V[-1]);ck('one interior different endpoints mixed A W B* orientation',np.linalg.norm(S@V[-1]-V[1]@ws[Dlist[0]]@adj(B)))
          if gap>=3:
             sb=V[2]; ab=V[1];y=[rng.integers(ni) for _ in range(4)]
             b0,b1,c0,c1=y; v2=adj(sb)@ab
             xl=ab@ws[b0]@adj(ab)@sb@ws[c0]@adj(sb);xr=ab@ws[b1]@adj(ab)@sb@ws[c1]@adj(sb)
             dd=(raw[b1]-raw[b0])%n;ee=(raw[c1]-raw[c0])%n
             cc2=abs(tau(ws[ee[0]*n+ee[1]]@v2@ws[dd[0]*n+dd[1]]@adj(v2)))**2
             ck('affine Gram uses relative time and signed differences',abs(tau(adj(xl)@xr))**2-cc2)
          phase_weights=rng.normal(size=ni)+1j*rng.normal(size=ni);phase_weights/=sum(abs(phase_weights))
          h=raw[rng.integers(ni)];R=haar(n);un=0j;fold=0j
          for aa,nu in enumerate(phase_weights):
             kk=(h-raw[aa])%n;k0=h[0]*n+h[1];W1=ws[kk[0]*n+kk[1]]; ph=tau(W1@adj(adj(ws[aa])@ws[k0]));
             un+=nu*ph.conj()*tau(ws[aa]@S@V[-1]@W1@adj(V[-1])@R)
             fold+=nu*tau(ws[aa]@S@V[-1]@adj(ws[aa])@ws[k0]@adj(V[-1])@R)
          ck('all-color cyclic free variable weighted equality',un-fold)
       # Exact remote symmetry (9) incl signed propagation, no stationarity of initial observable.
       D=haar(n);D=D@np.diag([1 if j<n//2 else -1 for j in range(n)])@adj(D)
       V=np.linalg.matrix_power(base,int(rng.choice([-5,-1,2,13])));K=int(rng.choice([-3,-1,1,2]))
       VK=np.linalg.matrix_power(V,K); powV=lambda k:np.linalg.matrix_power(V,k)
       dj=lambda j:powV(j)@D@adj(powV(j))
       X=haar(n)@np.diag(rng.normal(size=n))
       ks=[4*abs(K)*s+19 for s in range(5)]; terms=[];un=tau(X@VK)
       for z in ks:
          Y=dj(z)@X@dj(z+K);terms.append(Y)
          ck('actual remote involution bridge',tau(Y@VK)-un)
          neg['wrong remote shift sign fails']+=int(abs(tau(dj(z)@X@dj(z-K)@VK)-un)>1e-7)
       M=sum(terms)/len(terms);ck('remote average HS Cauchy',max(0,abs(un)**2-tau(adj(M)@M).real))
# Direct finite group half-window projection test in the regular dihedral trace, not assuming physical randomness.
for k in (3,4,5,7,11,17,23):
    states=list(itertools.product(range(k),range(2)));D=len(states)
    def left(j,e):
       x=np.zeros((D,D))
       for i,(u,f) in enumerate(states):x[states.index(((j+(-1)**e*u)%k,(e+f)%2)),i]=1
       return x
    a,b=left(0,1),left(1,1);P=(np.eye(D)+a)/2;Q=(np.eye(D)+b)/2;W=a@b;S=(W+W.T)/2
    ck('true half-space angle intertwining',np.linalg.norm(P@S@P-(2*P@Q@P-P)))
    ev=np.linalg.eigvalsh(P@Q@P)
    ref=np.sort(np.r_[np.zeros(k),(1+np.cos(2*np.pi*np.arange(k)/k))/2])
    ck('full dihedral angle empirical projection law',np.max(abs(ev-ref)))
    for j in range(-2*k,2*k+1):
       ck('remote odd reflection trace all signed finite modes',tau(a@np.linalg.matrix_power(W,j)))
if any(neg[k]<5 for k in ('not true for arbitrary non-PD multiplier','wrong remote shift sign fails')):raise AssertionError(neg)
print(json.dumps({'scope':'finite affine clocks, mixed apertures, cyclic graph and finite dihedral trace controls only','counts':dict(C),'max_errors':dict(E),'negative_controls':dict(neg)},indent=2,sort_keys=True))
