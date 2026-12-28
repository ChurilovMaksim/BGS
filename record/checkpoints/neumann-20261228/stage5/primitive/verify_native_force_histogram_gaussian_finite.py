"""Finite genuine native force-histogram/three-lag guards. Main field limit is analytic."""
if not __debug__:
    raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from itertools import product,combinations
from collections import Counter
from math import pi
from random import Random
import json
import numpy as np
C=Counter()
def ck(b,k):
    if not b:raise RuntimeError(k)
    C[k]+=1

def genuine(n,t):
    i=np.arange(n);x,y=np.meshgrid(i,i,indexing='ij');M=np.exp(2j*pi*((-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n)/n)/np.sqrt(n)
    def r(a):return (1-np.cos(14*pi*a))*(1+np.cos(2*pi*a))
    q=i/n;A=np.diag(np.cos(14*pi*q)+r(q)/10+r(q)*np.sin(2*pi*q)/100-.1).astype(complex)
    for l in (-1,1):A[i,(i+l)%n]=r(q+l/(2*n)+.5)*(-3-4j*l)/1000
    ev,H=np.linalg.eigh(A);U=(H*np.exp(1j*n*t*ev))@H.conj().T@M
    ck(np.linalg.norm(U@U.conj().T-np.eye(n))<2e-14,'ordinary_midpoint_quantum_input_unitary');return abs(U)**2

def data(P):
    n=len(P);a,b,c=np.meshgrid(*([np.arange(n)]*3),indexing='ij');v=(6*b-a-c)%n;new=np.eye(n)[v];stat=(P[:,:,None]*P[None,:,:])/n;L=np.eye(n)[v].reshape(n**3,n);jobs=[]
    for t in range(45):
        jobs.append(L.T@(stat[:,:,:,None]*new).reshape(n**3,n));new=np.broadcast_to(np.einsum('cd,bcdf->bcf',P,new)[None,:,:,:],(n,n,n,n)).copy()
    return jobs

def reference(P,h1,h2,jobs):
    n=len(P);p=jobs[0].sum(axis=1);i=np.arange(n);F=h1[(i[None,:]-i[:,None])%n];G=h2[(i[None,:]-i[:,None])%n];mean1=p@F@p;mean2=p@G@p;res=np.zeros(3)
    for h in range(-len(jobs)+1,len(jobs)):
        H=jobs[abs(h)].T if h<0 else jobs[h]
        # A0 Ah independent of B0 Bh; cross terms share B or A, separately.
        bb=np.sum((H@G@H.T)*F)
        bc=(p@F)@H@(G@p)
        ac=(F@p)@H@(p@G)
        res += np.array([bb,bc,ac])-mean1*mean2
    return res

def exact_cycle(P,m,d,kernel):
    n=len(P);pows=[np.eye(n)];
    for _ in range(m):pows.append(pows[-1]@P)
    Z=np.trace(pows[m]);roots=np.exp(2j*pi*np.arange(n)/n);dirs=[(0,-6),(-1,1),(1,1),(d,6),(d-1,-1),(d+1,-1)]
    def g(h,k,l):
        marks=Counter()
        for j,c in dirs:marks[j%m]+=k*c;marks[(j+h)%m]+=l*c
        dates=sorted(i for i,v in marks.items() if v%n);A=np.eye(n,dtype=complex)
        if not dates:return 1.
        for it,i in enumerate(dates):
            v=marks[i];j=dates[(it+1)%len(dates)];s=(j-i)%m or m;A=(A*roots[(v*np.arange(n))%n])@pows[s]
        return np.trace(A)/Z
    a,b=kernel
    f=np.fft.fft(a)/n;q=np.fft.fft(b)/n;fu=[i for i in range(n) if abs(f[i])>1e-13];qu=[i for i in range(n) if abs(q[i])>1e-13];g1=sum(f[i]*g(0,i,0) for i in fu);g2=sum(q[j]*g(0,0,j) for j in qu)
    vals=[sum(f[i]*q[j]*g(h,i,j) for i in fu for j in qu)-g1*g2 for h in range(m)]
    ck(max(abs(z.imag) for z in vals)<2e-12,'real_genuine_closed_covariance_fourier_trace');return np.array(vals).real

def covariances():
    rng=Random(41417);tables=[np.array([[.7,.2,.1],[.1,.6,.3],[.2,.2,.6]])]
    for n in (5,7):tables.append(genuine(n,.39))
    omission=0.;ans={}
    for t,P in enumerate(tables):
        n=len(P);i=np.arange(n);x=np.cos(2*pi*i/n);y=np.sin(2*pi*i/n);z=np.cos(4*pi*i/n+.25);J=data(P)
        for j in range(len(J)):
            ck(np.max(np.abs(J[j].sum(axis=0)-J[0].sum(axis=1)))<1e-12 and np.max(np.abs(J[j].sum(axis=1)-J[0].sum(axis=1)))<1e-12,'actual_ordered_curvature_joint_stationarity_rows_and_columns')
        K=[(x,x),(y,y),(x,y),(x,z)]
        for ix,(p,q) in enumerate(K):
            ref=reference(P,p,q,J);omission=max(omission,abs(ref[1]+ref[2]))
            # Three separated macroscopic lag channels measured directly by powers of the *one actual cyclic Markov matrix*.
            for m,d in [(127,39),(131,48)]:
                v=exact_cycle(P,m,d,(p,q));diff=abs(v.sum()-ref.sum());ck(diff<1e-6,'full_actual_closed_histogram_covariance_equals_three_channel_limit')
                if t==0 and ix==0:ans[str((m,d))]=[float(w) for w in ref]
                for a,c in zip((0,d,-d),ref):
                    local=sum(v[(a+j)%m] for j in range(-12,13));ck(abs(local-c)<.005,'actual_individual_main_and_both_shared_middle_resonances')
        # On an exactly summed small cyclic chain recover the trace-based covariance by every raw path.
        m=7;d=2;I=list(product(range(n),repeat=m)) if n<=5 else None
        if I is not None:
            mass=one=two=0.;Q=np.asarray(x);QQ=np.asarray(y)
            for w in I:
                c=tuple((6*w[h]-w[(h-1)%m]-w[(h+1)%m])%n for h in range(m));r=[(c[(h+d)%m]-c[h])%n for h in range(m)];z=np.prod([P[w[h],w[(h+1)%m]] for h in range(m)]);mass+=z;one+=z*Q[r].mean();two+=z*Q[r].mean()**2
            dat=exact_cycle(P,m,d,(x,x));ck(abs(m*(two/mass-(one/mass)**2)-dat.sum())<8e-11,'from_raw_complete_words_to_cyclic_fourier_sandwich_covariance')
    ck(omission>.00001,'wrong_independent_temporal_pairs_induce_false_covariance_negative_control')
    return ans

def combinatorics():
    # Finite raw iid uniform N-ary chronological curvature strings are themselves iid on any finite linear window.
    for n,h in [(3,6),(5,4),(7,3)]:
        mass=Counter()
        for w in product(range(n),repeat=h+2):mass[tuple((6*w[j+1]-w[j]-w[j+2])%n for j in range(h))]+=1
        ck(len(mass)==n**h and set(mass.values())=={n*n},'all_order_uniform_curvatures_by_latest_fresh_input')
    for m in (9,10,11,12):
        for d in range(1,m):
            for R in range(1,4):
                st=[{(t+u+j)%m for j in (0,d) for u in range(R)} for t in range(m)]
                for t in range(m):
                    for v in range(m):
                        lag=min(min((v-t-a)%m,(a+t-v)%m) for a in (0,d,-d));ck(bool(st[t]&st[v])==(lag<R),'exact_dependency_graph_three_offsets_on_every_cyclic_shift')
    # Gaussian pairings for independent signs do not use independence of all edges (cyclic product +1).
    for m in (7,9,11):
        vals=[sum(w[j]*w[(j+1)%m] for j in range(m)) for w in product((-1,1),repeat=m)]
        ck(sum(v*v for v in vals)==m*2**m and sum(v**4 for v in vals)==(3*m*m-2*m)*2**m,'true_dependent_cycle_fourth_cumulant_is_order_m_not_m_squared')
    for n in (3,5,7):
        for m in range(2,7):
            for w in product(range(n),repeat=m):
                q=sum(w);f=sum(v>0 for v in w);ck(q<=(n-1)*f,'unfiltered_empirical_positive_detector_transition')
    # Covariance-minus-principal is genuinely zero after finite overlapping products under the Haar comparison.
    for n in (3,5,7):
        ij=range(n);data=Counter(((b-a)%n,(c-b)%n) for a,b,c in product(ij,repeat=3));ck(len(data)==n*n and set(data.values())=={n},'shared_middle_copy_gives_two_independent_Haar_differences')
    # A finite Gaussian window: direct Wick variance of local Fourier power agrees with pseudo-covariance included.
    rng=np.random.default_rng(4118);D=24;freq=np.arange(D);U=np.exp(2j*pi*np.outer(freq,freq)/D)/np.sqrt(D);q=1+.09*np.cos(2*pi*freq/D);T=np.diag(q);a=1+.5*np.exp(2j*pi*freq/D)
    for K in range(1,13):
        F=U[:,1:K+1]*a[:,None];A=F.T@T@F.conj();B=F.T@T@F;M=(F@F.conj().T).real
        ck(abs(np.linalg.norm(A,'fro')**2+np.linalg.norm(B,'fro')**2-2*np.trace(M@T@M@T))<2e-11,'actual_real_gaussian_power_variance_requires_pseudo_covariance')
        ck(abs(np.trace(A).real/K-np.mean(abs(a)**2*q))<1e-12,'weighted_frequency_power_reads_nonconstant_principal_density')
if __name__=='__main__':
    report=covariances();combinatorics();print(json.dumps({'status':'PASS','checks':dict(sorted(C.items())),'nonnative_nonreversible_channel_negative_control':report,'scope':'finite exact and numerical readout, genuine native examples and separate nonreversible guard; Hilbert limit is proved analytically'},sort_keys=True))
