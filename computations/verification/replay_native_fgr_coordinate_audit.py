#!/usr/bin/env python3
"""Independent r=2 coordinate multiplication, angular cubature and cubically bounded Schur check. No sibling project imports."""
import os
for v in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[v]='1'
from fractions import Fraction as Q
import numpy as np
from scipy import sparse
from scipy.linalg import null_space,eigvals,eigvalsh
from itertools import product
from math import gcd
import json

def ck(x,s):
    if not x:raise ArithmeticError(s)
def fmt(x):return format(float(x),'.12g')
def T(v):a,b=v;return 3*a+2*b,4*a+3*b
def R(X):return np.stack(((3*X[:,0]+4*X[:,1])%1,(2*X[:,0]+3*X[:,1])%1),axis=1)
def modT(v,N):return tuple(int(x)%N for x in T(v))
def r(x):return (1-np.cos(14*np.pi*x))*(1+np.cos(2*np.pi*x))
def symbol(q,p):
    return np.cos(14*np.pi*q)+r(q)/10+r(q)*np.sin(2*np.pi*q)/100+r(q+.5)*(-3*np.cos(2*np.pi*p)+4*np.sin(2*np.pi*p))/500-.1
def coeffs():
    def dft(L):
        x=np.arange(L)/L;q,p=np.meshgrid(x,x,indexing='ij');raw=np.fft.fft2(symbol(q,p))/(L*L);C={}
        er=0.
        for i,j in product(range(L),repeat=2):
            k=i if 2*i<L else i-L;l=j if 2*j<L else j-L;v=raw[i,j]*4000;z=round(v.real)+1j*round(v.imag);er=max(er,abs(v-z))
            if z:C[k,l]=z/4000
        ck(er<1e-10,'canonical angular symbol gives integral coordinates via independent Fourier grid');return C
    C=dft(43);ck(C==dft(64) and len(C)==32 and (0,0) not in C,'two grids/native support');return C
def W(N,v):
    k,c=v;i=np.arange(N);m=np.zeros((N,N),complex);m[i,(i+c)%N]=np.exp(1j*np.pi*((k*(2*i+c))%(2*N))/N);return m
def Mmat(N):
    i=np.arange(N);X,Y=np.meshgrid(i,i,indexing='ij');return np.exp(2j*np.pi*((-pow(8,-1,N)*(3*X*X-2*X*Y+3*Y*Y))%N)/N)/np.sqrt(N)
def matrices(N,C):
    # Derive the entire finite Hessian using ordinary coordinate matrix commutators.
    # Sparsification exploits observed ordinary monomial locations, not a phase-space sine-graph formula.
    m=Mmat(N);I=np.arange(N);vs=list(product(range(N),repeat=2));idx={v:i for i,v in enumerate(vs)};D=np.zeros((N*N,N*N),complex);hs=[];Derr=0.
    for j,v in enumerate(vs):
        Y=m@W(N,v)@m.conj().T;target=W(N,modT(v,N));phi=np.vdot(target,Y)/N;Derr=max(Derr,np.max(abs(Y-phi*target)),abs(abs(phi)-1));D[idx[modT(v,N)],j]=abs(phi)**2
    ck(Derr<3e-13,'true metaplectic matrix action on constants (two alias phases cancel)')
    def table(n,advance=False):
        def w(v):O=W(N,v);return m@O@m.conj().T if advance else O
        P=w(n);cn=(T(n) if advance else n)[1]%N;Xr=[];Yr=[];Vr=[]
        rr=(I[:,None]*N+I[None,:]).ravel()
        for u,v in enumerate(vs):
            B=w(v);L=w((-v[0],-v[1]));d=(T(v) if advance else v)[1]%N
            PB=P@B-B@P;PL=P@L-L@P
            for A,a,H,b in ((PB,(cn+d)%N,L,-d%N),(B,d,PL,(cn-d)%N)):
                va=A[I,(I+a)%N];vb=H[I,(I+b)%N]
                cols=(((I+a)%N)[:,None]*N+((I+b)%N)[None,:]).ravel()
                Xr.append(rr*N*N+cols);Yr.append(np.full(N*N,u));Vr.append(np.multiply.outer(va,vb).ravel()/N)
        out=sparse.coo_matrix((np.concatenate(Vr),(np.concatenate(Xr),np.concatenate(Yr))),shape=(N**4,N**2)).tocsr()
        out.eliminate_zeros();return out
    G=np.zeros_like(D);Gsolo=np.zeros_like(D);H=np.zeros_like(D);Gaxis=np.zeros_like(D)
    pairs=[(u,T(u)) for u in C if T(u) in C];non=set(u for p in pairs for u in p)
    ck(set(pairs)=={((1,-1),(1,1)),((-1,1),(-1,-1))},'one-step orbit overlaps from integer T, not modulo N')
    for n,z in C.items():
        U=table(n);K=(U.conj().T@U).toarray();A=.5*abs(z)**2*K;G+=A
        if n not in non:Gsolo+=A
        if n in ((1,0),(0,1)):Gaxis+=K
    for n,h in pairs:H+=C[n]*np.conj(C[h])*(table(h).conj().T@table(n,True)).toarray()
    o=np.zeros(N*N);o[0]=1;u=np.ones(N*N);u[0]=0;u/=np.linalg.norm(u);per=np.stack((o,u));Qp=null_space(per);perm={j:idx[modT(v,N)] for j,v in enumerate(vs)};sets={};seen=set()
    for start in range(N*N):
        if start in seen:continue
        c=[];i=start
        while i not in seen: seen.add(i);c.append(i);i=perm[i]
        l=len(c)
        for k in range(l):
            phase=Q(k,l);x=np.zeros(N*N,complex);x[c]=np.exp(-2j*np.pi*k*np.arange(l)/l)/np.sqrt(l);sets.setdefault(phase,[]).append(x)
    vals=[];sec={};gmin=eigvalsh(Qp.conj().T@Gsolo@Qp)[0];axis=eigvalsh(Qp.conj().T@Gaxis@Qp)[0];mind=1.;zer=max(np.linalg.norm(per@A) for A in [G,H,Gsolo,Gaxis])
    for phase,V in sorted(sets.items()):
        z=np.exp(2j*np.pi*float(phase));X=np.stack(V,axis=1)
        if phase==0:X=X@null_space(per@X)
        if X.shape[1]==0:continue
        ck(np.linalg.norm(D@X-z*X)<5e-13,'dense bare eigenspaces agree with coordinate-derived true permutation')
        Z=X.conj().T@(G+np.conj(z)*H)@X;ev=eigvals(Z);lo=float(min(ev.real));vals.extend(ev.real.tolist());sec[str(phase)]={'multiplicity':len(ev),'real_damping_min':fmt(lo),'real_damping_max':fmt(max(ev.real)),'largest_imaginary_shift':fmt(max(abs(ev.imag)))}
    for t in (0.,.713,1.941,3.257,4.81,5.673):
        z=np.exp(1j*t);B=G+.5*(np.conj(z)*H+z*H.conj().T);mind=min(mind,eigvalsh(Qp.conj().T@(B-Gsolo)@Qp)[0])
    ck(zer<1e-11 and len(vals)==N*N-2 and min(vals)>=gmin-3e-13 and gmin>1/(80000*N**3) and mind> -1e-12,'positive full bare-sector spectrum with only identity/swap, singleton-floor controls')
    return vs,G,H,dict(N=N,dimension_of_nonconstant_sector=len(vals),bare_phases=sec,minimum_compressed_damping=fmt(min(vals)),maximum_compressed_damping=fmt(max(vals)),minimum_full_singleton_coercivity=fmt(gmin),unweighted_axis_graph_gap=fmt(axis),invariant_pair_residual=fmt(zer),dense_bare_permutation_error=fmt(Derr),all_z_sample_nonnegative_excess_lower_floor=fmt(mind))
def anative(N,points):
    J=np.arange(N);q=points[:,0,None]+J[None,:]/N;z=np.exp(2j*np.pi*points[:,1,None]);A=np.zeros((len(points),N,N),complex);A[:,J,J]=np.cos(14*np.pi*q)+r(q)/10+r(q)*np.sin(2*np.pi*q)/100-.1
    for c in [1,-1]:
        A[:,J,(J+c)%N]+=r(q+.5+c/(2*N))*((-3-4j*c)/1000)*(z if c>0 else z.conj())
    ck(np.max(abs(A-A.conj().swapaxes(1,2)))<1e-13,'literal midpoint spatial matrix Hermitian');return A
def cubature(C):
    def adv(v,j):
        for _ in range(j):v=T(v)
        return v
    bad={tuple(x-y for x,y in zip(u,adv(v,j))) for u,v,j in product(C,C,range(4))};bad.discard((0,0))
    for p in (127,193,257,353,509,769,1153):
        for a in range(2,p):
            if all((x+a*y)%p for x,y in bad):return p,a
    raise AssertionError('no rank-one quadrature')
def direct(N,C,vs,G,H,p,k):
    j=np.arange(p);x=np.stack((j/p,(j*k%p)/p),axis=1);m=Mmat(N);MM=np.kron(m,m);Id=np.eye(N);z=np.exp(0.713j)
    # Plane-wave-independent deterministic test with substantial correlation, native trace convention tr/N².
    b0=(N-1)//2; ids=[(0,b0),(1,b0-1)];f=np.zeros(N*N,complex)
    for i,v in enumerate(ids):f[vs.index(v)]=[1,-1][i]
    f/=np.linalg.norm(f);F=sum((f[u]*np.kron(W(N,v),W(N,(-v[0],-v[1]))) for u,v in enumerate(vs) if f[u]),np.zeros((N*N,N*N),complex))
    # Evaluate the literal x-space score, not its Weyl-generated algebra.
    def score(A):return np.array([np.kron(h,Id)+np.kron(Id,h) for h in A])
    def comm(A):return A@F-F@A
    Y=comm(score(anative(N,x)));X=x.copy();B=np.eye(N*N,dtype=complex);corr=[];mpnorm=N*N
    for it in range(4):
        V=B@comm(score(anative(N,X)))@B.conj().T;corr.append(np.vdot(Y,V)/(p*mpnorm));X=R(X);B=MM@B
    gg=np.vdot(f,G@f);hh=np.vdot(f,H@f);err=max(abs(corr[0]/2-gg),abs(corr[1]-hh),abs(corr[2]),abs(corr[3]))
    ck(err<2e-12,'independent base cubature of full 0/1/2/3-lag scores')
    res=dict(rank_one_grid=[p,k],probe_half_zero_lag=fmt(corr[0].real/2),probe_one_lag_real=fmt(corr[1].real),probe_one_lag_imag=fmt(corr[1].imag),scalar_native_coefficient_at_phase_0713=fmt((corr[0]/2+np.conj(z)*corr[1]).real),maximum_all_lag_discrepancy=fmt(err))
    fp=np.zeros(N*N,complex)
    for v,w in zip([(0,b0),(1,b0-1),(N-1,b0-1)],[1,1j,-1-1j]):fp[vs.index(v)]=w/2
    Pp=sum((fp[u]*np.kron(W(N,v),W(N,(-v[0],-v[1]))) for u,v in enumerate(vs) if fp[u]),np.zeros_like(F))
    A0=score(anative(N,x));A1=score(anative(N,R(x)));Y0=A0@Pp-Pp@A0;Y1=MM@(A1@Pp-Pp@A1)@MM.conj().T
    v0=np.vdot(Y0,Y0)/(2*p*mpnorm);v1=np.vdot(Y0,Y1)/(p*mpnorm)
    ck(abs(v1.imag)>1e-6 and abs(v1-np.vdot(fp,H@fp))<1e-12 and abs(v0-np.vdot(fp,G@fp))<1e-12,'nonreal independent unequal-time term resolves z-phase orientation')
    res['nonreal_oriented_probe']=dict(half_zero_lag=fmt(v0.real),lag_one_real=fmt(v1.real),lag_one_imaginary=fmt(v1.imag),loss_z_plus_i=fmt((v0-1j*v1).real),loss_z_minus_i=fmt((v0+1j*v1).real))
    if N>9:return res
    # True finite-β coordinate kick increments, even one-step and two-step first-return Q subtraction.
    def diag(A):
        out=[]
        for B0 in A:
            l,w=np.linalg.eigh(B0);out.append((np.add.outer(l,l).ravel(),np.kron(w,w)))
        return out
    X=diag(anative(N,x));RX=diag(anative(N,R(x)))
    def Yover(c,B,h):
        l,V=c;t=l[:,None]-l[None,:];return V@((np.expm1(1j*h*t)/h)*(V.conj().T@B@V))@V.conj().T
    target=-(gg+np.conj(z)*hh)
    rows=[]
    for h in (.06,.02,.006,.002,.0005):
        d0=0j;d1=0j
        for sign in (-1,1):
            b=h*sign;W0=[MM@Yover(c,F,b)@MM.conj().T for c in RX];av=sum(W0)/p
            cross=sum(np.vdot(F,Yover(c,w-av,b)) for c,w in zip(X,W0))/(mpnorm*p)
            d1+=.5*cross
        for l,V in X:
            U=V.conj().T@F@V;dif=l[:,None]-l[None,:];d0+=np.sum(abs(U)**2*(-2*np.sin(h*dif/2)**2/h**2))
        d0/=mpnorm*p;obs=d0+np.conj(z)*d1;err=abs(obs-target)
        rows.append(dict(beta=fmt(h),observed_real=fmt(obs.real),predicted_real=fmt(target.real),absolute_complex_error=fmt(err),error_over_beta_squared=fmt(err/(h*h))))
    ck(float(rows[-1]['absolute_complex_error'])<1e-6 and float(rows[-1]['absolute_complex_error'])<1e-4*float(rows[0]['absolute_complex_error']),'central finite true-coordinate kicks approach exact Schur coefficient quadratically')
    res['central_finite_kick_readout']=rows
    return res
def budget():
    H=Q(15,10**16);c=Q(1,80000);q=Q(20,21);g=4*Q(31,10)*Q(117,100)
    ck(g<15 and 42*H< Q(1,2) and (84+42+1764+Q(1,3))*15**3<7*10**6,'weighted K, Neumann, cubic budgets')
    c3=14*10**6*80000*Q(1,10**16);c4=(5000+7*10**6*Q(1,10**16))**2*80000*Q(1,10**32)
    ck(c3<Q(1,1000) and c4<Q(1,1000) and c3+c4<2,'literal z=unit contradiction')
    ck(2*Q(3,10)**2<1 and 2*Q(7,5)**2>1,'simple square guards')
    return dict(G2_exact=str(g),cubic_remainder_beta3=str((84+42+1764+Q(1,3))*15**3),normalized_norm_squared_cubic=str(c3),normalized_norm_squared_quartic=fmt(float(c4)))
def run():
    C=coeffs();p,a=cubature(C);out=[]
    for N in [3,5,7,9,15]:
        v,G,H,d=matrices(N,C)
        if N<=9:d['independent_base_cubature']=direct(N,C,v,G,H,p,a)
        out.append(d)
    return dict(perturbation_coordinate='beta=Nt; fixed odd N then compatible-twist clock m, not pinned spectral mixing',mode_count=len(C),true_active_orbit_pairs=[[list(x),list(T(x))] for x in C if T(x) in C],fgr=out,absolute_schur_budget=budget())
if __name__=='__main__':print(json.dumps(run(),indent=2))
