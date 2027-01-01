"""Finite models exhibit the distinction between per-clock Bessel and true limiting atoms; no continuum proof by computation."""
from pathlib import Path
from math import factorial,pi,exp,cos,log
from fractions import Fraction as R
from itertools import product
from collections import Counter
import sympy as sy
import numpy as np
from scipy.special import gammainc
import hashlib,json,sys
root=Path(__file__).resolve().parent
proof=root/'continuum_return_atom_majorization_and_true_gamma_deficit.md'
sha=hashlib.sha256(proof.read_bytes()).hexdigest()
cnt=Counter()
def ck(key,x):
    if not x:raise RuntimeError('FAIL '+key)
    cnt[key]+=1
ck('frozen continuum proof',sha=='ff14ebd8cf44fee3b904df1d987c40d39db2de6ae8965f5d9e17a40003da3af7')
# Direct exact integrals of true disk automorphism coefficients in Dirichlet norm.
z=sy.Symbol('z');I=sy.I
for a in [sy.Rational(1,3),-sy.Rational(3,5),(2+I)/5]:
    B=(z+a)/(1+sy.conjugate(a)*z)
    for k in range(1,7):
        for l in range(1,7):
            form=sy.cancel(k*B**(k-l-1)*sy.diff(B,z))
            # Only possible interior pole at -a. Boundary winding normalizes without
            # any Fourier truncation or assumption that the boundary marginal is Haar.
            res=sy.residue(form,z,-a)
            ck('unitary Dirichlet area exact rational residues',sy.simplify(res-(k if k==l else 0))==0)
rng=np.random.default_rng(20270101);circ=np.exp(2j*pi*np.arange(8192)/8192);K=30;J=512;ks=np.arange(1,K+1);js=np.arange(1,J+1);H=np.cumsum(ks**-2.)
examples=[]
for a in [0,.28,-.48,.61j,.71*np.exp(.3j)]:
    F=(a+circ)/(1+np.conj(a)*circ)
    arr=np.fft.fft(F[None,:]**ks[:,None],axis=1)/len(circ);C=arr[:,1:J+1];U=np.sqrt(js[None,:]/ks[:,None])*C
    ck('true disk-to-circle phase',max(abs(abs(F)-1))<2e-15)
    for k in ks:ck('component harmonic not Haar',abs(arr[k-1,0]-a**k)<5e-14)
    ck('true conformal unitary first columns',np.max(abs(U@U.conj().T-np.eye(K)))<3e-8)
    A=C/ks[:,None]
    ck('true singular value partial-sum bound',np.max(np.cumsum(np.linalg.svd(A,compute_uv=False)**2)-H)<1e-10)
    # Choose both extremal and unrelated observation projections to stress rank-r rearrangement.
    _,_,v=np.linalg.svd(A,full_matrices=False)
    for r in [1,2,4,8,12,25]:
        vec=v[:r].conj().T
        ck('extremal rank-r mass',np.sum(abs(A@vec)**2)<=H[r-1]+2e-11)
        jj=rng.choice(J,size=r,replace=False)
        ck('fixed frequency set',np.sum(abs(A[:,jj])**2)<=H[r-1]+2e-11)
        vec=np.linalg.qr(rng.normal(size=(J,r))+1j*rng.normal(size=(J,r)))[0]
        ck('arbitrary rank-r phase',np.sum(abs(A@vec)**2)<=H[r-1]+2e-11)
    mo=np.sum(abs(C)**2/(ks[:,None]**2),axis=0);m1=abs(C[0])**2
    for j in range(50):
        ck('weighted one-atom bound',np.sum(abs(C[:,j])**2/ks)<=1+3e-12)
        ck('first harmonic forced at saturation',2*mo[j]-1<=m1[j]+3e-12)
    if a==0: ck('sharp monomial equality',np.max(abs(mo[:K]-1/ks**2))<5e-15)
    else:
        ck('centering component matters',abs(arr[0,0])>.1)
        # Example S_N=z*phi_a(z^d), many distinct finite m=k+jd collapse near jc.
        # The exact per-row occupation need not capture the limiting j-carrier.
        j=0;single=np.max(abs(A[:,j])**2);merged=mo[j]
        ck('genuine scaled-clock coalescence',merged>single+.001)
        examples.append({'abs_a':round(abs(a),3),'j1_largest_single_contribution':round(float(single),6),'j1_limiting_merged_subtotal':round(float(merged),6)})
# Exact discrete counterexample to identifying alpha>0 at a single integer m:
# pick S_N=z*(a+z^d)/(1+a z^d), complex exponential sample reproduces b_{k,k+jd}.
a=.38;d=23;SN=circ*(a+circ**d)/(1+a*circ**d);ft=np.fft.fft(((a+circ)/(1+a*circ))[None,:]**ks[:6,None],axis=1)/len(circ)
for k in range(1,7):
    arr=np.fft.fft(SN**k)/len(circ)
    for j in range(21):
        ck('actual finite collapsing Fourier supports',abs(arr[k+j*d]-ft[k-1,j])<1e-13)
        ck('true adjacent coefficient absent',abs(arr[k+j*d+1])<2e-14)
# Genuine gamma mark anti-concentration, many shapes including arbitrary multiplicity.
for c in np.linspace(.5,2,101):
    for k in [1,2,3,7,21,41,97]:
        x=1/c
        p=gammainc(k,x+1/16)-gammainc(k,x-1/16)
        ck('fresh exponential/gamma interval anti-atom',0<=p<=1/8+1e-15)
for L in np.linspace(3,13,91):
    y=.001
    v=y/pi**2*(log(1+(L/y)**2)+2)
    ck('true smoothed mark error',v<1/256)
s=R(2,10**10)
ck('mesh rational upper',2+R(2*13*1002)/s<131*10**12)
ck('mesh probability rational upper',131*10**12*32*R(1,10**36)/s**2<R(1,4))
ck('Cayley rational upper',4*s*2100**2/R(1,2)<R(1,64))
ck('rare-exception contradiction',1-R(1,4)-R(1,8)>R(1,8))
# Negative controls: constant field's zero atom can exceed the positive-only bound.
if '--adverse-zero' in sys.argv:ck('deliberately treating zero atom as positive',sum(1/k**2 for k in range(1,1000))<=1)
if '--adverse-haar-component' in sys.argv:ck('deliberately assuming automatic conditional Haar',abs(np.mean((.5+circ)/(1+.5*circ)))<1e-5)
print(json.dumps({'status':'PASS','scope':'finite tests only; does not decide the cold pair or certify the limiting proof','proof_sha256':sha,'counts':dict(cnt),'total':sum(cnt.values()),'scaled_coalescence':examples},sort_keys=True,indent=2))
