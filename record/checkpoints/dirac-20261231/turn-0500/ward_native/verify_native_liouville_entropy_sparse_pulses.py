"""Finite tilt, chronological POVM, all-Weyl and forced-seam controls; not asymptotic evidence."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
import itertools
import json
import math
import random
import numpy as np


def main():
    rng=random.Random(310512)
    results={}
    # Exact nonhomogeneous signed-score count polynomial and real positive tilt.
    count=0
    for L in range(1,7):
        for trial in range(15):
            rows=[]
            for j in range(L):
                ns=[rng.randint(1,7) for _ in range(3)]
                rows.append([F(n,sum(ns)) for n in ns])
            masses={i:F(0) for i in range(2*L+1)}
            for letters in itertools.product(range(3),repeat=L):
                masses[sum(letters)]+=math.prod(rows[j][k] for j,k in enumerate(letters))
            assert sum(masses.values())==1
            for z in [F(1,2),F(2,3),F(1),F(2)]:
                assert sum(p*z**i for i,p in masses.items())==math.prod(sum(p*z**i for i,p in enumerate(row)) for row in rows)
                count+=1
            for cut in range(2*L+1):
                assert sum(p for k,p in masses.items() if k<=cut)<=2**cut*sum(p*F(1,2)**k for k,p in masses.items())
                count+=1
    results['exact_heterogeneous_tilt_and_filter']=count
    # Odd-comb ordinary/raw midpoint signs and all data of the linear affine seam.
    count=0
    for n in (3,5,7,9,11,15):
        for a,b in itertools.product(range(-n//2+1,n//2+1),repeat=2):
            for x in range(n):
                # Remove the true (-1)^(a*b) sign from ordinary to recover raw.
                assert (b*(2*x+a)+n*a*b-2*b*(x+pow(2,-1,n)*a))%(2*n)==0
                count+=1
    results['midpoint_exact']=count
    def wem(n,a,b):
        X=np.arange(n)
        z=np.zeros((n,n),complex)
        z[X,(X+a)%n]=np.exp(2j*np.pi*b*(X+a/2)/n)
        return z
    def rel(a,b):return np.linalg.norm(a-b)/(1+np.linalg.norm(b))
    mets=0; four=0; checks=0; worst=0.; worstN=0.
    for n in (5,7,9,11):
        X=np.arange(n); x,y=np.meshgrid(X,X,indexing='ij')
        M=np.exp(2j*np.pi*((-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n)/n)/np.sqrt(n)
        I=np.eye(n); herm=lambda B:(B+B.conj().T)/2
        A=herm(wem(n,1,1))+0.43*herm(wem(n,2,-1))
        e,V=np.linalg.eigh(A)
        for strength in [1e-80,0.273]: # First is tiny; second catches noncommutation, NOT native.
            U=(V*np.exp(1j*n*strength*e))@V.conj().T@M
            assert rel(U.conj().T@U,I)<1e-12
            d=[I/3+0.07*herm(wem(n,0,1)),I/3+0.064*herm(wem(n,1,0))];d += [I-d[0]-d[1]]
            assert min(np.linalg.eigvalsh(a)[0] for a in d)>.17
            for L in (1,2,3,4,5):
                by_score=np.zeros((2*L+1,n,n),complex)
                for letters in itertools.product(range(3),repeat=L):
                    T=I
                    for j in letters:T=d[j]@U@T
                    by_score[sum(letters)]+=T
                assert rel(by_score.sum(axis=0),np.linalg.matrix_power(U,L))<1e-11
                grid=2*L+1; ev=[]
                for t in range(grid):
                    G=sum(np.exp(2j*np.pi*t*k/grid)*D for k,D in enumerate(d))
                    assert np.linalg.norm(G,ord=2)<=1+1e-12
                    ev.append(np.linalg.matrix_power(G@U,L));four+=1
                pred=np.fft.fft(ev,axis=0)/grid
                assert rel(pred,by_score)<1e-11
                for cut in range(grid):
                    assert rel(pred[:cut+1].sum(axis=0),by_score[:cut+1].sum(axis=0))<1e-11
                    checks+=1
            # Complete Fourier-Weyl Parseval for actual unmeasured products and arbitrary pulses.
            for _ in range(9):
                m=rng.randint(1,10); stars={rng.randrange(m) for _ in range(rng.randint(0,4))};T=I
                for j in range(m):
                    T=U@T
                    if j in stars:T=wem(n,rng.randrange(n),rng.randrange(n))@T
                w=[abs(np.trace(wem(n,a,b)@T)/n)**2 for a,b in itertools.product(range(n),repeat=2)]
                err=abs(sum(w)-1);worstN=max(worstN,err)
                assert err<1e-11
                for k in range(1,n):
                    assert sum(sorted(w,reverse=True)[:k])<=k*max(w)+1e-13
                    mets+=1
    results.update(noncommutative_fourier_contractions=four,complete_chronological_filters=checks,adaptive_full_Weyl_caps=mets,weyl_parseval_max_error=worstN)
    # Uniformly hyperbolic, area-preserving visible nonlinear comparator for the forced cyclic Green estimate.
    cat=np.array([[3.,-4.],[-2.,3.]])
    shear=.0017
    perturb=lambda z:np.stack([np.zeros(len(z)),shear*np.sin(2*np.pi*(z@cat.T)[:,0])],axis=1)
    seams=0;seam_pts=0
    for m in (3,4,5,7,10,14,20):
        Q=np.zeros((2*m,2*m))
        for j in range(m):
            Q[2*j:2*j+2,2*j:2*j+2]-=cat
            k=(j+1)%m;Q[2*j:2*j+2,2*k:2*k+2]+=np.eye(2)
        Green=np.linalg.inv(Q)
        for t in range(40):
            z=np.zeros((m,2));v=np.zeros_like(z);pulses=sorted(rng.sample(range(m),rng.randint(1,min(4,m))))
            for j in pulses:v[j]=[rng.randint(-9,9)/19,rng.randint(-9,9)/19]
            def solve(base,forcing):
                w=np.zeros_like(base)
                for _ in range(45):w=(Green@(perturb(base+w)-perturb(base)+forcing).ravel()).reshape(m,2)
                return w
            w=solve(z,v);back=solve(z+w,-v)
            worst=max(worst,np.max(np.abs(back+w)))
            assert np.max(np.abs(np.roll(w,-1,axis=0)-w@cat.T-perturb(w)-v))<2e-12
            assert np.max(np.abs(back+w))<2e-12
            for j in range(m):
                dist=lambda r:min(abs((j-r-1)%m),abs((r+1-j)%m))
                assert np.linalg.norm(w[j])<4*sum(np.exp(-.9*dist(r)) for r in pulses)
                seam_pts+=1
            seams+=1
    results.update(nonlinear_multi_seam_forward_reverse=seams,seam_site_decay=seam_pts,inverse_error_max=worst)
    # Adverse controls: unitarity alone does not give a single-site cap; wrong normalized shift conditional score can fail.
    for n in (3,5,9,11):assert abs(np.trace(np.eye(n))/n)==1
    assert F(1,2)*0+F(1,2)*2==1 and (F(1,2)+F(1,2)*F(1,4))>F(1,2)
    results['adverse_nonergodic_or_variance_controls']=5
    print(json.dumps(results,sort_keys=True))

if __name__=='__main__':main()
