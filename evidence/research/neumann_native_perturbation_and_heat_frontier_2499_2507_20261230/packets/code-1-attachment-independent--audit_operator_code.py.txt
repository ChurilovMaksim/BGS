#!/usr/bin/env python3
"""Independent all-lift sampling against polarized, displaced Hermite packets; finite controls only."""
if not __debug__:raise RuntimeError('No optimized verifier mode.')
import itertools as it,json,math
from collections import Counter
import numpy as np
from scipy.special import eval_hermite
cnt=Counter();worst={};rng=np.random.default_rng(20261230)
def close(x,y,k):
    e=np.max(abs(x-y))/(1+max(np.max(abs(x)),np.max(abs(y))))
    if e>1e-10:raise AssertionError((k,e))
    cnt[k]+=1;worst[k]=max(worst.get(k,0),e)
def ck(v,k):
    if not bool(v):raise AssertionError(k)
    cnt[k]+=1
def e(x):return np.exp(2j*np.pi*x)
def ft(n):return e(np.arange(n)[:,None]*np.arange(n)[None,:]/n)/np.sqrt(n)
def chirp(n,c):return e(c*np.arange(n)**2/(2*n))
def bare(n):
    f=ft(n);cc=np.diag(chirp(n,2));a=f@cc@f.conj().T
    return f@f@a@cc@a
def gaussian(h,x):return 2**.25*np.exp(-np.pi*x*x)*eval_hermite(h,np.sqrt(2*np.pi)*x)/np.sqrt(2**h*math.factorial(h))
def run(N,M):
    K=N-M;sig=np.sqrt(N/M/K);eta=np.sqrt(K/N/M);j=np.arange(N)[:,None];k=np.arange(M)[None,:];b=j-k
    h0=np.rint((K*j/N-b)/M).astype(int);zmax=2+math.ceil(10*eta)
    def sample(a,f):
        x=np.zeros((N,M),dtype=complex)
        for t in range(-zmax,zmax+1):
            d=b+(h0+t)*M;y=sig*(d-K*j/N);x+=np.sqrt(eta)*a[d%K]*f(y)
        return x
    a=rng.normal(size=K)+1j*rng.normal(size=K);a/=np.linalg.norm(a)
    for i,(l0,p) in enumerate([(0.0,0.0),(.35,-.73),(-.56,.26),(.51,.21)]):
        f=lambda x:e(p*x)*gaussian(i,x-l0)
        ff=lambda y:(-1j)**i*e(-(y-p)*l0)*gaussian(i,y-p)
        m=sample(a,f)
        close(ft(N)@m@ft(M).conj().T,sample(ft(K)@a,ff),'complex_displaced_Hermite_paired_exact_Fourier')
        for c in (-4,2):
            close(chirp(N,c)[:,None]*chirp(M,c).conj()[None,:]*m,sample(chirp(K,c)*a,lambda x:e(-c*x*x/2)*f(x)),'paired_exact_chirp')
        for u,l in [(1,-2),(-2,1),(3,2),(-1,-1)]:
            lhs=N*e(u*(j+l/2)/N)*np.roll(m,-l,axis=0)-M*e(u*(k-l/2)/M)*np.roll(m,l,axis=1)
            w=e(u*(np.arange(K)+l/2)/K)*np.roll(a,-l)
            v=lambda x,t:e(-u*t*(x+t*l/2))*f(x+t*l)
            rhs=N*sample(w,lambda x:v(x,1/math.sqrt(N/M*K)))-M*sample(w,lambda x:v(x,sig))
            close(lhs,rhs,'actual_signed_generator_on_displaced_Hermite')
            wrong=N*e(u*(j+l/2)/N)*np.roll(m,-l,axis=0)-M*e(-u*(k+l/2)/M)*np.roll(m,-l,axis=1)
            if np.linalg.norm(wrong-rhs)>1e-3:cnt['wrong_signed_second_shore_witness']+=1
    if math.gcd(math.gcd(N,M),K//math.gcd(N,M))>1:cnt['noncoprime_h_kappa_pairs']+=1
    Sk=np.stack([sample(x,lambda y:gaussian(0,y)).ravel() for x in np.eye(K)],axis=1)
    vals,vec=np.linalg.eigh(Sk.conj().T@Sk);J=Sk@(vec@np.diag(vals**(-.5))@vec.conj().T)
    DN,DM,DK=map(bare,(N,M,K));B=DN@J[:,0].reshape(N,M)@DM.conj().T
    def gauss_word(A,c0):
        # Apply G=(F C F^-1) C (F C F^-1) F^2 in right-to-left order. F^2 fixes even profiles.
        for typ in ('F','C','F','C','F','C','F'):
            if typ=='F':c0/=np.sqrt(A);A=1/A
            else:A+=2j
        return A,c0
    A,c0=gauss_word(1+0j,2**.25+0j)
    bp=2**.25*c0/np.sqrt(1+A)
    ck(abs(abs(bp)-10**(-.25))<1e-12,'direct_plane_chirp_phase_and_modulus')
    mu=sample(DK[:,0],lambda y:c0*np.exp(-np.pi*A*y*y))
    input0=Sk[:,0].reshape(N,M)
    close(DN@input0@DM.conj().T,mu,'bare_word_with_true_complex_phase_not_modulus')
    if M>=31:
        Bcols=np.stack([(DN@J[:,k].reshape(N,M)@DM.conj().T).ravel() for k in range(K)],axis=1)
        err=np.linalg.norm(J.conj().T@Bcols-bp*DK,2)
        ck(err<1e-3,'whole_polar_range_compression_at_one_bare_step')
for N,M in [(5,3),(9,3),(21,3),(33,15),(35,21),(43,31),(49,47),(75,51)]:run(N,M)
L=3+2*np.sqrt(2);ck(np.sqrt(2)*L**(-39/2)+5000e-80*L**78<2e-15,'fixed_39_numerical_floor_checks')
print(json.dumps({'scope':'finite physical generator and metaplectic lift controls, no BGS limit','counts':dict(sorted(cnt.items())),'worst_rel':worst,'total':sum(cnt.values())},sort_keys=True,indent=2))
