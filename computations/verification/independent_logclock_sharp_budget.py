#!/usr/bin/env python3
"""Independent matrix/time-domain checks; does not import the author's verifier."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if sys.flags.optimize: raise SystemExit("refusing disabled assertions")
from fractions import Fraction as Q
from collections import Counter
import itertools,json,math
import numpy as np
rng=np.random.default_rng(413042); c=Counter()
def weight(t): return 16*max(Q(0),1-4*abs(t-Q(3,2)))**2
def qsum(ns,ks):
    for n,k in zip(ns,ks):
        for r in range(k):
            # Direct sum, bounded variation quadrature uniform even in the offset.
            g=sum((weight(Q(h,n)) for h in range(r,2*n+1,k)),Q(0))
            assert abs(Q(k,n)*g-Q(8,3))<=Q(32*k,n)
            c['rational_variation_sandwiches']+=1
        # Branched scalar split: direct Fourier on actual 41-multiplicities or a balanced grid.
        z=2*np.pi*np.array([(i%k)/k for i in range(n)])
        a=np.array([np.sqrt(float(i+2))/(n+1)**.5 for i in range(n)])/n**3
        ms=np.arange((5*n+3)//4,7*n//4+1)
        p0=np.exp(1j*np.outer(ms,z)).mean(axis=1)
        pa=np.exp(1j*np.outer(ms,z+a)).mean(axis=1)
        assert np.all(np.abs(pa-p0)<=ms*max(abs(a))+4e-13)
        p0=np.where(ms%k==0,1.0,abs(p0)); occ=np.array([float(weight(Q(int(h),n))) for h in ms])
        assert abs(float(np.dot(occ,p0*p0)-np.dot(occ,abs(pa)**2)))<=sum(2*occ*ms*max(abs(a)))+1e-10
        assert np.all(abs(pa[ms%k==0])>=1-ms[ms%k==0]*max(abs(a))-2e-13)
        c['individual_split_canonical_powers']+=len(ms);c['all_visited_simple_peaks']+=sum(ms%k==0)
def charge():
    N=41; K=11;T=5
    vs=[9,8,8,8,8];lab=np.repeat(np.arange(T),vs)
    bare=np.exp(2j*np.pi*lab/T); tags=(lab[:,None]-lab[None,:])%T
    H=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
    D=lambda t:(H*np.asarray(t))@H.conj().T
    theta=(np.arange(N)+.21)*2*np.pi/N; ygrid=2*np.pi*np.arange(K)/K
    phase=np.exp(1j*theta); actual=D(phase)
    pick=[]
    for x in theta:
        delta=np.angle(np.exp(1j*(ygrid-x))); w=np.cos(delta/2)**8
        w[abs(delta)>.91]=0;w/=sum(w);pick.append(rng.choice(K,p=w))
    target=ygrid[pick];W=D(np.exp(1j*target))
    assert np.linalg.norm(actual-W,2)<=.91+2e-14
    assert np.linalg.norm(actual@W-W@actual,2)<1e-14
    for j in range(N):
        assert np.linalg.norm(W@H[:,j]-np.exp(1j*target[j])*H[:,j])<4e-15
        c['exact_common_eigenvector_coordinates']+=1
    # Uniform Fejer window inequality including after a generic split. Measures accessed by the matrices directly.
    for split in (0,1):
        alpha=np.sqrt(np.arange(2,N+2))/math.sqrt(N+1)
        theta2=target+split*alpha/N**3
        def seq(h):
            V=D(np.exp(1j*theta2*h))
            p=np.bincount(tags.ravel(),weights=(abs(V)**2).ravel(),minlength=T)/N
            for z in range(T):
                b=np.mean([np.trace(V.conj().T @ ((bare**j)[:,None]*V*(bare.conj()**j)[None,:]))/N
                           * np.exp(-2j*np.pi*z*j/T) for j in range(T)])
                assert abs(b-p[z])<2e-12
            return np.array([p[0],sum(p*p)])
        gen={}; A=lambda h: gen.setdefault(h,seq(h)) if h not in gen else gen[h]
        k=9
        tri=[1-abs(r)/(k+1) for r in range(-k,k+1)]
        cap=sum(w*A(h) for w,h in zip(tri,range(-k,k+1)))
        for b in (-8923117,-111,-11,-7,0,9,83,40011,7543105):
            sm=sum(w*A(b+h) for w,h in zip(tri,range(-k,k+1)))
            assert np.all(sm<=cap+2e-10)
            sub=sum(A(b+h) for h in range(-k//2+1,k//2+1))
            assert np.all(sub<=2*cap+1e-9)
            c['all_start_nonperiodic_positive_clocks']+=2
        for seqnum in range(2):
            dates=[-4,-1,0,3,7,10]
            G=np.array([[A(i-j)[seqnum] for j in dates] for i in dates])
            assert np.linalg.eigvalsh(G).min()>-1e-10;c['full_matrix_positive_Gram']+=1
    for q in range(25):
        w=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)); w/=np.linalg.norm(w)/math.sqrt(N)
        S=np.sort(rng.choice(np.arange(11),size=7,replace=False))+q*731
        coeff=np.array([np.trace(w.conj().T@D(phase**h))/N for h in S])
        gram=np.array([[np.mean(phase**(j-i)) for j in S] for i in S])
        assert sum(abs(coeff)**2)<=max(np.linalg.eigvalsh(gram))+5e-12
        c['common_nonscalar_matrix_input']+=1
def jackson():
    # Finite combinatorial count rather than floating polynomial convolution.
    K,H,p=53,3,4
    a=Counter(map(sum,itertools.product(range(H),repeat=p)))
    f=Counter()
    for x,v in a.items():
        for y,w in a.items(): f[x-y]+=v*w
    grid=2*np.pi*np.arange(K)/K
    for shift in range(11):
        x=(shift+1.)/11
        mass=abs(np.exp(1j*np.outer(grid-x,np.arange(H))).sum(axis=1))**(2*p)
        assert abs(sum(mass)/(K*f[0])-1)<2e-14
        mass/=sum(mass)
        for h in range(-K//2+1,K//2+1):
            t=sum(mass*np.exp(1j*h*grid))
            calc=f[h]/f[0]*np.exp(1j*h*x)
            assert abs(t-calc)<3e-14;c['positive_grid_integer_multiplicity_Fourier']+=1
    # Independent nonidentical complex centered variables, with nonzero second moments and biased laws.
    for n in range(2,7):
        z=rng.normal(size=(n,4))+1j*rng.normal(size=(n,4)); r=rng.uniform(.15,.83,n)
        a=np.exp(1j*rng.uniform(0,6,n));b=np.exp(1j*rng.uniform(0,6,n))
        E2=E4=0
        for bits in itertools.product((0,1),repeat=n):
            bits=np.array(bits,bool);prob=np.prod(np.where(bits,r,1-r))
            xi=np.where(bits,a,b)-(r*a+(1-r)*b)
            val=np.linalg.norm(xi@z)**2
            E2+=prob*val;E4+=prob*val**2;c['complex_nonisotropic_fourfold_pairing']+=1
        tr=sum(np.linalg.norm(x)**2 for x in z)
        assert E2<=4*tr+1e-12 and E4<=48*tr**2+1e-12
qsum([41,113,347,829],[7,11,13,17]);charge();jackson()
native41=sum((weight(Q(m,41))*(1 if m%5==0 else Q(1,41**2)) for m in range(83)),Q(0))
assert native41==Q(60072000,2825761)
print(json.dumps({'counts':{k:int(v) for k,v in sorted(c.items())},'native41_bare':str(native41),'integral_of_weight':'8/3','weight_total_variation':'32','status':'PASS'},indent=2,sort_keys=True))
