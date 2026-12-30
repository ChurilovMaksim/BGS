"""Independent finite controls for all-level Gaussian. Source/Weyl spin signs and thermal ladder.
Direct bare tensor entries with whole coordinate wrapping; compare sampled Hermite projectors
constructed from rectangular Zak sections, not orbit-center convention. Finite, not asymptotic."""
import hashlib, pathlib, math,json
import numpy as np
from scipy.special import eval_hermite,gammaln
sha='51685946213bd244b3b3f17c5fce53fcb67cf81f191d6e8410fec720d3fa67c0'
src=pathlib.Path('/workspace/shared/neumann-20261230/operator62/native_all_level_gaussian_coherence_dichotomy_and_thermal_ladder.md')
if hashlib.sha256(src.read_bytes()).hexdigest()!=sha: raise RuntimeError('wrong source')
def check(t,err=0,msg=''):
    if not t: raise ValueError([err,msg])
def u(n,y):
    # Scaled Hermite recurrence in the orthonormal basis; no high-monomial overflow.
    a=2**.25*np.exp(-np.pi*y*y)
    if n==0:return a
    b=2*np.sqrt(np.pi)*y*a
    if n==1:return b
    for j in range(1,n): a,b=b,2*np.sqrt(np.pi/(j+1))*y*b-np.sqrt(j/(j+1))*a
    return b
count=0; mx=0; rankcount=0; negcount=0; alias=0; marginal=0; wrong=0
for N,M in [(5,3),(9,3),(15,9),(21,3),(21,15),(35,25),(39,21),(63,9),(33,27),(57,21)]:
    K=N-M; D=N*M; h=math.gcd(N,M);a=M//h;b=N//h;kap=K//h;L=N*M//h;eta=(K/D)**.5
    for theta in [.5,1,1.8]:
        gamma=np.pi*K/(2*D)*theta; J=math.ceil((48/gamma)**.5); ls=np.arange(-J,J+1);gl=np.exp(-gamma*ls**2); den=gl.sum()**2
        for s in range(h):
            t=np.arange(L); j=(s+t)%N;k=t%M
            mat=np.zeros((L,L),complex)
            for l,weight in zip(ls,gl):
                # independently of named orbit phase: multiply actual left and conjugate right entries.
                y=j/N+l/(2*N)-(k/M+l/(2*M))
                mat[t,(t+l)%L]+=weight*(gl@np.exp(2j*np.pi*ls[:,None]*y))/den
            e=np.linalg.eigvalsh(mat)
            normerr=np.max(np.abs(mat-mat.conj().T));check(normerr<5.e-13,normerr,'Hermitian')
            # direct sampled rectangular Gaussian sections (all lifts d congruent j-k mod M)
            # choose enough aliases independent of small M and unequal N ratio. Target J=56 shell terms.
            lifts=np.arange(-64,65);d=(j-k)[:,None]+M*lifts; q=j[:,None]/N
            vals=(N/(M*K))**.5*(d-K*q)
            r=(theta-1)/(theta+1); pref=np.sqrt(1-r*r)/(theta**.5*eta**2*den)
            mat2=np.zeros((L,L))
            maxshell=1 if theta==1 else 48
            for z in range(maxshell):
                w=u(z,vals)*np.sqrt(eta)
                for residue in range(s,K,h):
                    v=np.sum(w*((d-residue)%K==0),axis=-1);mat2+=pref*r**z*np.outer(v,v)
            err=np.max(abs(mat-mat2));check(err<4.e-11,err,'section vs true Gaussian');mx=max(mx,float(err));count+=1
            if theta==1:
                 check(np.sum(e>1.e-9)==kap,e[:5].tolist(),'critical rank');rankcount+=1
            if theta<1:
                 check(e[0]<-.02,float(e[0]),'negative eigenvalue');negcount+=1
            alias+=int(math.gcd(h,kap)>1)
            wrong+=int(np.max(abs(mat-mat2.T))<1e-10 and theta!=1 and
               abs(np.trace(mat)-pref*kap)>0.02)
    # Twirl surviving coefficients, including labels multiples of M,N, directly as conjugate phases.
    def ksum(w,n):
        return abs(np.mean(np.exp(2j*np.pi*np.arange(n)*w)))**2
    for d in range(0,3*L+1):
        m1=ksum((1/N-1/M)*d,N);m2=ksum((1/N-1/M)*d,M)
        if d%N==0 or d%M==0: check(abs(m1*m2-(d%L==0))<1.e-10,d,'partial trace'); marginal+=1
check(alias>0 and negcount>0 and wrong>0)
print(json.dumps(dict(source=sha,exact_matrices=count,max_lifts_and_tensor_error=mx,critical_ranks=rankcount,subcritical_negative_checks=negcount,nontrivial_gcd_h_kappa_matrix_cases=alias,twirl_partial_trace_tests=marginal,wrong_zeroth_only_trace_models_excluded=wrong),sort_keys=True))
