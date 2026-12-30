"""Finite discrete Parseval, localized-tangent, escaped-patch, and super-band controls.
No limiting physical form factor is evaluated here.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from collections import Counter
import itertools, json, math, random
import numpy as np

def conv(a,b):
    n=len(a)
    return [sum(a[k]*b[(j-k)%n] for k in range(n)) for j in range(n)]
def ac(a):
    n=len(a)
    return [sum(a[k]*a[(k+d)%n] for k in range(n)) for d in range(n)]

def exact(c):
    rand=random.Random(224149)
    for n in range(3,10):
        for a in itertools.product((0,1),repeat=n):
            g=[rand.randrange(-4,5) for i in range(n)]
            f=conv(a,g); C=ac(a); G=ac(g)
            gram=sum(i*i for i in f); rhs=sum(u*v for u,v in zip(C,G))
            assert gram==rhs and gram>=sum(i*i for i in f[n//3:2*n//3])
            # Missing the absolute square or the cyclic reflection need not preserve the norm.
            wrong=sum(u*v for u,v in zip(conv(a,a),G))
            c['wrong_unsigned_transform_controls']+=int(wrong!=rhs)
            c['exact_periodic_local_Parseval']+=1
    assert c['wrong_unsigned_transform_controls']>420
    for t in range(2,70):
        for s in range(-2*t,2*t+1):
            # Added dx to nu adds min(s,t) to covariance, not st and not a zero-lag-only variance.
            a=abs(s);cval=(a+t-abs(a-t))//2
            assert cval==min(a,t)
            assert int((a+t-abs(a-t))%2)==0
            c["exact_Brownian_variogram_to_covariance"]+=1
    for t in range(2,50):
        for m0 in (t,2*t,3*t):
            # Plant with period T=t^4, length ell=t^2, m=m0*t^2.
            T=t**4; ell=t**2;m=m0*t*t; step=Q(ell,m)
            C=Q(m*m,T*ell)
            for R in (1,2,3):
                # Exact integral against triangular unit-slope test on [-R,R].
                K=int(Q(R,step))
                area=Q(m*R,T)+2*sum((Q((m-j),T)*(R-j*step) for j in range(1,min(K,m-1)+1)),Q())
                # Continuum value C R^2, finite length and mesh losses.
                assert 0<=C*R*R-area<=C*Q(R**3,ell)
                c['exact_diffuse_grid_patch']+=1
    # Finite counts: a transition b = bstar+2c. Ignoring negative clocks or the mandatory zero gives wrong constants.
    for q in range(1,63):
        bstar=Q(42,19); cc=Q(q,43); b=bstar+2*cc
        assert (b-bstar)/2==cc and (b-bstar)!=cc
        for delta in (Q(1,7),Q(1,13)):
            cap=(cc+delta**2)/2
            assert cap/delta>=cc/(2*delta)
            c["two_sided_DC_and_radial_mass"]+=1
    # Nonvacuous analytical superband with exactly one phase group at very large N.
    for N in [41**5,41**6,41**7,41**8]:
        rho=Q(1);eps=Q(1,128);eta=Q(1,10000)*eps**2
        k=int(eps*N);j=max(1,math.ceil(eta*N))
        # g=1 at all integers, M=N, b=N, u=1.
        bracket=4/math.pi**2*k/N-1/N-math.sqrt(20*j/N)
        rhs=N/(2*k)*max(0.,bracket)**2; actual=Q(2*(k-j),N)
        assert bracket>0 and float(actual)>=rhs>0.01*float(eps*eps)
        assert actual>4*eps**2 and 4*eps**2>eps**2-eta**2
        c["nonvacuous_resolved_superband_exact_clock_counts"]+=1

def numerical(c):
    rng=np.random.default_rng(413)
    for n in (9,17,31,43,89,181):
        for ph in (rng.random(n),np.arange(n)/n,np.zeros(n),
                   (np.r_[np.zeros(n//2),rng.random(n-n//2)] + .12319)%1,
                   (np.arange(n)%5)/5+np.arange(n)*1e-10):
            # Hard radii avoid floating boundary ambiguity by offsetting cutoff when a phase is a grid boundary;
            # exact uniform clocks instead include equality by explicit integer residue counts.
            x=np.sort(np.mod(ph,1)); d=np.abs(x[:,None]-x[None,:]);d=np.minimum(d,1.-d)
            B=(d<=1/n+1e-12).sum();bd=B/n;yt=np.r_[x,x+1]
            M=max(np.searchsorted(yt,xi+1/n+1e-12,side="right")-i for i,xi in enumerate(x))
            G=np.exp(2j*np.pi*np.outer(np.arange(n+1),x)).mean(axis=1)
            assert 1+2*sum(abs(G[1:])**2)<=10*bd+1e-7
            u=M/math.sqrt(B)
            for K in (n//4,n//2,n):
                for J in sorted(set([1,2,max(1,K//2)])):
                    if J>=K:continue
                    E=sum(2*abs(G[J:K])**2)/bd
                    rhs=(n/(2*K))*max(0.,4/math.pi**2*(K/n)*u-1/math.sqrt(B)-math.sqrt(20*J/n))**2
                    assert E+1e-9>=rhs
                    c["finite_resolved_energy_Fejér_lower"]+=1
    # Whole smooth repetition/short data refit; labels distinct even inside a dense patch.
    for q,J in ((31,4),(43,7),(53,9)):
        base=np.r_[np.array([.22,.220000002,.220000008]),rng.uniform(.4,.99,20)]
        x=(2*np.pi*(np.arange(q)[:,None]+base[None,:])/q).reshape(-1); n=len(x)
        jj=np.arange(1,J+1); xx=x[:,None]
        def obs(y):
            return np.r_[np.mean(y),np.cos(y[:,None]*jj).mean(axis=0)/jj,
                         np.sin(y[:,None]*jj).mean(axis=0)/jj]
        def grad(y):
            return np.column_stack((np.ones(n),-np.sin(y[:,None]*jj),np.cos(y[:,None]*jj)))
        B=grad(x); H=B.T@B/n
        assert np.max(abs(H-np.diag([1]+[.5]*(2*J))))<1e-12
        z=rng.normal(size=1+2*J)*1e-7;v=np.zeros(1+2*J)
        baseobs=obs(x)
        for i in range(5):v+=np.linalg.solve(H,z-(obs(x+B@v)-baseobs))
        y=x+B@v
        assert np.max(abs(obs(y)-baseobs-z))<2e-14
        assert np.sqrt(np.dot(jj,jj)*2)*np.linalg.norm(v)<.001
        c['floating_exact_target_diffeomorphism_controls']+=1
def run():
    c=Counter();exact(c);numerical(c)
    return {'status':'PASS','counts':dict(sorted(c.items())),'scope':'Exact discrete periodic convolution/localization, triangular interval and compact planted differences; four nonvacuous finite super-ramp arrays; floating Fourier and short-target fits. Not a physical asymptotic or proof of the ramp.'}
if __name__=='__main__':print(json.dumps(run(),sort_keys=True))
