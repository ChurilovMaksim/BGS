#!/usr/bin/env python3
"""Finite thermal/Fock controls + two-time kernel and exact count-word replicas + true continuum N=3 reverse score."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import combinations, permutations,product
import json, math
import numpy as np
import scipy.special as sp
rng=np.random.default_rng(180697)
res={}
# Exact CUE thermal Gibbs excitation, digit-union and finite variational controls.
thermal=0
for L,bet in product(range(2,38),(.9,1,1.3,2,4,8,16,30,80)):
    j=np.arange(0,8*L+8);e=(np.pi*j/L)**2;mu=np.pi**2
    zz=np.logaddexp(0,-bet*abs(e-mu)).sum();pn=sp.expit(-bet*(e-mu));G=np.zeros(len(j));G[:L]=1
    assert zz<=1+2*L/(bet*np.pi**2)+1e-12 and pn.sum()<=L+1+L/(bet*np.pi**2)+1e-12
    assert abs(pn-G).sum()<=1+2*L/(bet*np.pi**2)+1e-12
    # Fermionic grand-canonical log Z decomposition incl eigenvalue j=L exactly at mu.
    logz=np.logaddexp(0,-bet*(e-mu)).sum()
    assert np.isclose(logz,bet*(L*mu-e[:L].sum())+zz,rtol=1e-14,atol=2e-10)
    thermal+=1
res['thermal_partition_and_occupation']=thermal
patterns=0
for N in range(5,35):
    z=np.r_[rng.random(N-1)*N,0] if N%2 else rng.integers(0,N,N)
    ell=max(1,N//8); bounds=np.arange(0,N//2+1,ell);m=len(bounds)-1
    if not m:continue
    jumps=np.unique([(u-a)%N for a in z for u in bounds]);words=set()
    for t in (jumps+(np.roll(jumps,-1)-jumps)%N/2)%N:
        h=(z+t)%N;words.add(tuple(np.sum((h>=a)&(h<b)) for a,b in zip(bounds,bounds[1:])))
    assert len(words)<=N*(m+1)+1;patterns+=len(words)
res['distinct_rotation_count_words']=patterns
# Independent finite state exact noncolliding cycle.  Occupied (−1,0,1); periodic since three particles odd.
rep=blocks=fac=derivative=0
for M,s in product([7,9,11],[.16,.41]):
    grid=np.arange(M);modes=np.arange(-(M//2),M//2+1); phi=np.exp(2j*np.pi*grid[:,None]*modes[None,:]/M)/np.sqrt(M);E=1-np.cos(2*np.pi*modes/M);occ=abs(modes)<=1
    conf=np.array(list(combinations(grid,3)));J=len(conf);T=2*s
    A=np.linalg.det(phi[np.ix_(grid,np.where(occ)[0])][conf]); phase=A[0]/abs(A[0]);A=(A/phase).real
    assert np.min(A)>1e-3;Q=A*A
    def transition(t):
        H=((phi*np.exp(-t*E))@phi.conj().T).real
        D=np.linalg.det(H[conf[:,None,:,None],conf[None,:,None,:]])
        P=np.exp(t*E[occ].sum())*D*A[None,:]/A[:,None]
        assert P.min()>-1e-13 and np.max(abs(P.sum(axis=1)-1))<5e-14
        return P
    P=transition(s);P2=transition(T)
    assert np.max(abs((P.T*Q).T-Q*P.T))<1e-13 and np.max(abs(P@P-P2))<1e-13
    Kfull=(phi[:,occ]@phi[:,occ].conj().T).real
    Ku=(phi[:,occ]*np.exp(T*E[occ]))@phi[:,occ].conj().T
    Kd=-(phi[:,~occ]*np.exp(-T*E[~occ]))@phi[:,~occ].conj().T
    Ext=np.block([[Kfull,Kd],[Ku,Kfull]])
    B=np.arange(4);mask=np.zeros((J,M),bool);mask[np.arange(J)[:,None],conf]=1
    # Root word law B includes all 16 binary Janossy cylinder probabilities and their discrete derivatives.
    dec=np.zeros((J,16));bs=1<<np.arange(4)
    for a in grid:
        word=mask[:,(B+a)%M]@bs;dec[np.arange(J),word]+=1/M
    p=P@dec; prod=(p.T*Q)@p; actual=(dec.T*Q)@P2@dec
    assert np.max(abs(actual-prod))<4e-15
    lap=prod-np.outer(Q@p,Q@p);assert np.linalg.eigvalsh(lap)[0]>-1e-14
    for _ in range(24):
        v=rng.integers(-2,3,16)
        assert abs(v@lap@v-((p@v-Q@(p@v))**2@Q))<2e-13;rep+=1
    sets=[tuple(z) for i in [1,2] for z in combinations(B,i)]
    for a in sets:
        for b in sets:
            h=mask[:,a].all(axis=1);k=mask[:,b].all(axis=1);expected=(Q*h)@P2@k
            idx=np.r_[a,np.array(b)+M];calc=np.linalg.det(Ext[np.ix_(idx,idx)]).real
            assert abs(expected-calc)<1e-14;blocks+=1
    # Direct two-time Janossy exclusion/receiving-root rotation vs joint Markov law; ext determinant order up to 8.
    def inc(pat):
        occupied=[i for i in B if pat>>i&1];vac=[i for i in B if i not in occupied]
        for k in range(len(vac)+1):
            for ext in combinations(vac,k): yield occupied+list(ext),(-1)**k
    for v,w in [(0,0),(1,3),(3,2),(4,9),(7,6),(15,15),(10,5)]:
        for shift in range(M):
            calc=0.
            for a,x in inc(v):
                for b,y in inc(w):
                    pts=a+[M+(shift+i)%M for i in b]; calc+=x*y*np.linalg.det(Ext[np.ix_(pts,pts)]).real
            inside=(mask[:,B]@bs==v); outside=(mask[:,(B+shift)%M]@bs==w)
            assert abs(calc-(Q*inside)@P2@outside)<2e-14;fac+=1
    # Exact derivative tagged density, including equal grid coordinates when summing quadrature: no wrong exclusion.
    v=phi[:,occ];dv=v*(2j*np.pi*modes[occ]/M)
    for a,b in product(grid,repeat=2):
        mat=np.array([dv[a],v[b]]);target=np.linalg.det(mat@mat.conj().T).real
        got=sum(abs(np.linalg.det(np.array([dv[a],v[b],v[c]])))**2 for c in grid)
        assert abs(got-target)<1e-14 and got<=np.sum(abs(dv[a])**2)*np.sum(abs(v[b])**2)+1e-14;derivative+=1
res.update(replica_word_covariances=rep,two_time_correlation_determinants=blocks,two_time_full_janossy_exclusions=fac,tagged_derivative_slater_insertions=derivative)
# True N=3 full circle conditional derivative score; no zero-charge truncation: compare 2 grids for each source & age.
perms=list(permutations(range(3)));sgns=[(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3)) for p in perms]
base=(-1,0,1)
def kernel_score(y,s,K,m):
    ofs=np.array([.19,.47,.81]); coeffs=np.zeros((5,m,m,m),complex)
    def val(k):
        ks=np.array([[k[j] for j in p] for p in perms]);a=np.exp(2j*np.pi*ks@np.array(y)/3)*sgns
        return np.r_[a.sum(),a@(2j*np.pi*ks/3)],ks
    vx,_=val(base)
    for k in combinations(range(-K,K+1),3):
        v,ks=val(k);ch=v[0]/vx[0];dch=(v[1:]-ch*vx[1:])/vx[0]
        fc=np.exp(-2*np.pi**2*s/9*(sum(j*j for j in k)-2))*np.conj(np.r_[ch,dch])
        phase=np.exp(2j*np.pi*ks@ofs/m)*sgns;ink=tuple(ks.T%m)
        coeffs[(slice(1,5),*ink)]+=fc[:,None]*phase[None,:]
        if k==base: coeffs[(0,*ink)]+=phase
    a,w,*dw=np.fft.ifftn(coeffs,axes=(-3,-2,-1))*m**3
    q=abs(a)**2/6; f=(w/a).real;assert f.min()>1e-7 and abs(np.mean(q*f)-1)<5e-13
    grad=(np.array(dw)/a).real
    M=np.einsum('iabk,jabk,abk->ij',grad,grad,q/f)/m**3
    assert np.linalg.eigvalsh(M)[0]>-1e-12 and np.linalg.eigvalsh(M)[-1]<=1/s+1e-9
    # Independent centering: conditional score integrates to zero under the correct conditional density.
    assert max(abs((q*grad).mean(axis=(1,2,3))))<2e-12
    return M
sc=[]
for y,s in product([(0.,.75,1.5),(.04,.31,1.07),(.11,.96,2.24)],[.18,.32,.5]):
    a=kernel_score(y,s,7,23);b=kernel_score(y,s,9,32)
    assert np.max(abs(a-b))<1e-7
    sc.append(float('%.8g'%np.linalg.eigvalsh(b)[-1]))
res.update(true_U3_reverse_radial_information_matrix_tests=len(sc),true_U3_largest_scores=sc)
print(json.dumps(res,indent=2,sort_keys=True))
