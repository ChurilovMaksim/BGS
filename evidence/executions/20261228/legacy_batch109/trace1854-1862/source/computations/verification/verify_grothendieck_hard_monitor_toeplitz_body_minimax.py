#!/usr/bin/env python3
"""Finite block-Toeplitz, calibrated polynomial and sharp path-horizon mechanisms; not tower asymptotics."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
import math
import numpy as np


def main():
    rng=np.random.default_rng(954173);count={}
    def inc(n,k=1):count[n]=count.get(n,0)+k
    def unit(n):
        x=rng.standard_normal((n,n))+1j*rng.standard_normal((n,n));q,r=np.linalg.qr(x);return q*np.exp(-1j*np.angle(np.diag(r)))
    def norm(a):return float(np.linalg.norm(a,2))
    def near(a,b,t=2e-8):assert norm(np.asarray(a)-np.asarray(b))<=t
    def block(c):
        h=len(c)-1;return np.block([[c[j-i] if j>=i else c[i-j].conj().T for j in range(h+1)] for i in range(h+1)])
    def completion(c):
        T=block(c);qt,v=np.linalg.eigh((T+T.conj().T)/2);keep=qt>1e-10;assert qt[0]>-1e-10
        X=np.sqrt(qt[keep])[:,None]*v[:,keep].conj().T;k=len(c[0]);left=X[:,:-k];right=X[:,k:];u,s,vh=np.linalg.svd(left,full_matrices=False);rr=s>1e-8
        w=u[:,rr];z=right@vh[rr,:].conj().T/s[rr];near(z.conj().T@z,np.eye(len(s[rr])));wc=np.linalg.svd(w.conj().T,full_matrices=True)[2][w.shape[1]:].conj().T;zc=np.linalg.svd(z.conj().T,full_matrices=True)[2][z.shape[1]:].conj().T
        U=z@w.conj().T+zc@wc.conj().T;E=X[:,:k];near(U.conj().T@U,np.eye(len(U)));near(U@left,right);near(E.conj().T@E,np.eye(k));assert len(U)<=len(c)*k
        for i,kc in enumerate(c):near(E.conj().T@np.linalg.matrix_power(U,i)@E,kc)
        return U,E
    def atoms(n,k,case):
        if case=='point':return np.array([-.31]),[np.eye(k)]
        if case=='parity':return np.array([0.,math.pi]),[.5*np.eye(k),.5*np.eye(k)]
        E=unit(n)[:,:k];ph=np.linspace(-2.8,2.4,n)+.071*np.sin(np.arange(n)*1.15);return ph,[np.outer(row.conj(),row) for row in E]
    for k in (1,2,3):
        for h in (1,2,3,5):
            for case in ('point','parity','dense'):
                ph,at=atoms(2*k*(h+1)+1,k,case);c=[sum(np.exp(1j*s*f)*P for f,P in zip(ph,at)) for s in range(h+1)];U,E=completion(c);inc('unitary_gram_completions_including_singular');inc('recovered_matrix_moments',h+1)
                if case=='parity' and h>=2:near(c[1],np.zeros((k,k)));near(c[2],np.eye(k));assert norm(c[2]-c[1]@c[1])>.99;inc('negative_not_powers')
                if k>1 and case=='dense':assert max(norm(P@V-V@P) for P in at for V in at)>1e-4;inc('noncommutative_positive_atomic_weights')
        for N in (5,8,11):
            A=unit(N)@np.diag(np.linspace(.05,1.,N))@unit(N);Z=unit(N)[:,:k]
            for h in range(1,7):
                C=[Z.conj().T@np.linalg.matrix_power(A,j)@Z for j in range(h+1)];T=block(C);assert np.linalg.eigvalsh(T)[0]>-1e-10;inc('outer_contraction_toeplitz_positivity')
    # Matrix trigonometric-polynomial floors and coefficient signs for noncommuting measures.
    for ell in (40,57,80):
        p=min(ell//5,(4*ell//3)//8);a=ell//4;b=3*ell//4;r=math.exp(-20/ell);u=np.sin(np.arange(1,ell+1)*math.pi/(ell+1));gamma=[u[:ell-s]@u[s:]/(u@u) for s in range(ell)];mixture=.017;plate=[1 if j<=a else 0 if j>=b else (b-j)/(b-a) for j in range(ell)];j=np.arange(ell);ngrid=4*ell;ts=np.arange(ngrid)*2*math.pi/ngrid
        for k in (1,2,3):
            phi,aa=atoms(k*4+3,k,'dense');F=[];G=[]
            for t in ts:
                vals=[];vals2=[]
                for ph in phi:
                    ang=(t+ph)*j;vals.append(1+2*np.sum((np.array(plate)*r**j*np.cos(ang))[1:]));vals2.append(mixture+(1-mixture)*abs(np.exp(1j*ang)@u)**2/(u@u))
                M=sum(z*P for z,P in zip(vals,aa));Mc=sum(z*P for z,P in zip(vals2,aa));assert np.linalg.eigvalsh(M)[0]>=20/(8*ell)-1e-12 and np.linalg.eigvalsh(Mc)[0]>=mixture-1e-12;F.append(M);G.append(Mc);inc('sampled_matrix_polynomial_floors')
            fa,ga=np.fft.fft(np.array(F),axis=0)/ngrid,np.fft.fft(np.array(G),axis=0)/ngrid;near(fa[0],np.eye(k));near(ga[0],np.eye(k))
            for s in range(1,p+1):
                C=sum(np.exp(1j*ph*s)*P for ph,P in zip(phi,aa));near(fa[s],r**s*C);near(ga[s],(1-mixture)*gamma[s]*C);assert 0<=1-gamma[s]+1e-12 and 1-gamma[s]<=.5*(math.pi*s/(ell+1))**2+1e-12;inc('two_exact_filtered_coefficients',2)
    # Exact integer corridor, strict margin and uniform horizon comparison, with data near alpha=a included.
    for alpha,a in ((Q(1,10),Q(3,5)),(Q(1,2),Q(2,3)),(Q(97,100),Q(1)),(Q(2,7),Q(17,11))):
        beta=(alpha+a)/2;eta=(a-beta)/8
        for L in (1200,1721,4099,8247):
            p=int(alpha*L)//8
            for h in range(1,p+1):
                s=min(h,int(eta*L));z=beta*L/(2*s);n=2*math.ceil(z);T=n*s;assert 1<=s<=h and s>=min(Q(1),4*eta/alpha)*h;assert T%2==0 and beta*L<=T<beta*L+2*s<a*L and n+1<=(beta+3*eta)*L/s;inc('exact_all_horizon_clocks')
    # Variable-n observation with nonzero rank exceptions and explicit end error, and a true model lower rate.
    for n in (2,3,4,5,7,10,15,20,22):
        for leak in (0.,.0009,.03):
            J=np.diag(np.ones(n-1),-1).astype(complex);J[0,-1]=leak*np.exp(.71j);U=unit(2);A=np.zeros((n+2,n+2),complex);A[:2,:2]=U;A[2:,2:]=J
            P=np.zeros_like(A);P[:2,:2]=np.linalg.matrix_power(U,n);eps=norm(np.linalg.matrix_power(A,n)-P);assert abs(eps-leak)<1e-12
            for f in np.linspace(-2.6,2.55,9):
                q=np.exp(-1j*f)*A;H=(q+q.conj().T)/2;lam=np.linalg.eigvalsh(H)[-3];assert lam<=math.cos(math.pi/(n+1))+eps+eps**2+2e-12;inc('variable_observation_rank_interlacing')
    for L in range(8,101):
        for s in range(1,L//8+1):
            n=math.ceil(L/s);gap=1-math.cos(math.pi/(n+1));assert .5*(s/L)**2<=gap<=5*(s/L)**2;inc('two_sided_path_minimax_scales')
            if L in (16,33,57):
                J=np.diag(np.ones(L-s),-s).astype(complex);f=.39;A=np.exp(-1j*f)*J;assert abs(np.linalg.eigvalsh((A+A.conj().T)/2)[-1]-(1-gap))<2e-12;inc('actual_shift_power_extremal_defects')
    # Non-Toeplitz data must not be admitted merely because every entry has norm at most one.
    for x in (Q(1),Q(-1)):
        h=x;u=Q(-1);quad=Q(3)-4*x*h+2*u;assert abs(h)<=1 and abs(u)<=1 and quad<0;inc('negative_coordinatewise_contractivity')
    print('PASS: finite Toeplitz body, nongeometric targets and uniform variable-horizon lower mechanism')
    print('; '.join(f'{k}={count[k]}' for k in sorted(count)))
    print('Integer/rational mechanisms and floating matrix fixtures only; neither the actual asymptotic native upper rank nor Brouwer existence is established numerically.')

if __name__=='__main__':main()
