if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from pathlib import Path
from fractions import Fraction as F
import json, hashlib, numpy as np
R=np.random.default_rng(413811)
p=Path(__file__).with_name('full_native_partial_trace_reciprocal_density_rank_linear_criterion.md')
sha='f7312def6ef929a943fbe3522f8ce319308a706cd0559147ab1f1b242929b061';assert hashlib.sha256(p.read_bytes()).hexdigest()==sha

def ptr(A,n):return np.trace(A.reshape(n,n,n,n),axis1=1,axis2=3)
def fcalc(A,n,a):
    B=np.linalg.solve(np.eye(A.shape[0])+a*a*n*n/2*A,np.eye(A.shape[0]))
    T=a*ptr(B,n)
    return np.trace(np.linalg.inv(np.eye(n)+T)).real/n,B

def randU(n):return np.linalg.qr(R.normal(size=(n,n))+1j*R.normal(size=(n,n)))[0]
poisson=comp=rank=0;worst=0.;bound_margin=0.
for n in (2,3,4,5,7):
    for _ in range(6):
        theta=R.uniform(-np.pi,np.pi,size=n);theta[1]=theta[0] if _%2 else theta[1]
        V=randU(n);U=(V*np.exp(1j*theta))@V.conj().T
        W=np.kron(U,U.conj());S=np.eye(n*n)-(W+W.conj().T)/2
        for a in (.013,.1,.4,1.3,6.1):
            v,B=fcalc(S,n,a);s=np.sqrt(1+(a*n)**2);r=(s-1)/(s+1)
            delta=theta[:,None]-theta[None,:]
            t=a/s*np.sum((1-r*r)/((1-r)**2+2*r*(1-np.cos(delta))),axis=1)
            expF=np.mean(1/(1+t));err=abs(v-expF)
            assert err<1e-10;worst=max(worst,err);poisson+=1
            # Arbitrary compression; build embedded inverse and independent PSD block update.
            k=int(R.integers(1,n*n));Q=randU(n*n)[:,:n*n-k]
            Sc=Q.conj().T@S@Q
            Bc=Q@np.linalg.solve(np.eye(n*n-k)+a*a*n*n/2*Sc,Q.conj().T)
            D=B-Bc;ed=np.linalg.eigvalsh((D+D.conj().T)/2)
            assert min(ed)>-1e-9 and sum(ed>1e-8)<=k and sum(abs(ed))<=k+1e-8
            fc=np.trace(np.linalg.inv(np.eye(n)+a*ptr(Bc,n))).real/n
            assert fc>=v-1e-9 and fc-v<=a*k/n+1e-9;comp+=1
            # Positive rank-k additions, no small norm assumption; trace-norm contraction.
            A=R.normal(size=(n*n,k))+1j*R.normal(size=(n*n,k));Sp=S+100*A@A.conj().T
            fp,Bp=fcalc(Sp,n,a);D=Bp-B;ed=np.linalg.eigvalsh((D+D.conj().T)/2)
            assert sum(abs(ed)>1e-7)<=k and sum(abs(ed))<=k+1e-7
            E=ptr(D,n);assert sum(abs(np.linalg.eigvalsh((E+E.conj().T)/2)))<=sum(abs(ed))+1e-7
            assert abs(fp-v)<=a*k/n+1e-8;rank+=1

# Exact rational deficit identity, including escaped mean, for heterogeneous
# nonnegative components. Verify Cauchy bound by squaring rational inequality.
scalar=mixture=0
for den in range(1,28):
    for num in range(0,81):
        x=F(num,den);assert F(1,2)-x/(1+x)==(1-x)/4+(x-1)**2/(4*(1+x));scalar+=1
for _ in range(900):
    d=int(R.integers(2,30));rr=R.integers(0,40,d);xx=[F(int(z),20) for z in rr]
    mean=sum(xx)/d
    if mean>1:xx=[x/mean for x in xx];mean=F(1)
    value=sum(x/(1+x) for x in xx)/d;deficit=F(1,2)-value
    assert deficit==(1-mean)/4+sum((x-1)**2/(4*(1+x)) for x in xx)/d
    assert deficit>=0 and (sum(abs(x-1) for x in xx)/d)**2<=8*deficit
    assert (deficit==0)==all(x==1 for x in xx);mixture+=1

# Actual integer periodic multiplicity counts p-adic comparator and positive
# Poisson diagnostic: independent FFT convolution of integer residue counts.
# Full scalar trace diagnostic vs reciprocal trace: increasing raw mass despite
# reciprocal tending toward 1/2 as the broad scale increases. Finite tests only.
fixtures=[]
for prime,powers in ((5,(3,4,5,6)),(41,(1,2,3))):
    for n in powers:
        N=prime**n;i=np.arange(N,dtype=np.int64);counts=np.bincount((i*i)%N,minlength=N)
        for a in (.3,.1,.03,.01,.003,.001):
            kernel=a/(1+(a*N)**2*np.sin(np.pi*i/N)**2)
            t=np.fft.irfft(np.fft.rfft(counts)*np.fft.rfft(kernel),n=N)
            assert t.min()>-1e-9
            reciprocal=np.dot(counts,1/(1+t))/N;raw=np.dot(counts,t)/N
            assert 0<reciprocal<1 and raw>=a*np.dot(counts,counts)/N-1e-10
            fixtures.append([prime,n,a,float(reciprocal),float(raw)])

# Adverse density and lost-intensity comparators: clock, half-empty density-two
# block, and all labels coincident. The first is a unit density and the latter two fail.
adverse=[]
N=12000;i=np.arange(N);a=.015
kernel=a/(1+(a*N)**2*np.sin(np.pi*i/N)**2)
for counts,expected,tol in [(np.ones(N),.5,.004),(np.r_[np.full(N//2,2),np.zeros(N//2)],1/3,.015),(np.r_[N,np.zeros(N-1)],0,.01)]:
    t=np.fft.irfft(np.fft.rfft(counts)*np.fft.rfft(kernel),n=N)
    val=np.dot(counts,1/(1+t))/N;assert abs(val-expected)<tol;adverse.append([float(val),expected])

# Exact truncation factor M/(1+c M)^2 ≤1/(4c) and reciprocal difference identity.
local=0
for cnum in range(1,12):
    for d in range(1,13):
        c=F(cnum,d)
        for M in (0,1,2,8,31,100,10000000):
            assert F(M)/(1+c*M)**2<=1/(4*c)
            for tail in (F(0),F(1,17),F(5),F(10**7)):
                u=c*M+F(2,7);assert M*(1/(1+u)-1/(1+u+tail))<=tail/(4*c);local+=1
out=dict(proof_sha256=sha,exact_reciprocal_scalar_controls=scalar,exact_density_mixture_controls=mixture,exact_local_tail_controls=local,arbitrary_unitary_pair_resolvent_formula_controls=poisson,compression_positive_rank_controls=comp,rank_surgery_controls=rank,max_poisson_error=worst,padic_comparator_controls=len(fixtures),padic_fixtures=fixtures,density_adverse_fixtures=adverse,scope='finite arbitrary unitary controls and p-adic comparators; actual asymptotic unevaluated')
print(json.dumps(out,sort_keys=True));Path(__file__).with_suffix('.json').write_text(json.dumps(out,sort_keys=True)+'\n')
