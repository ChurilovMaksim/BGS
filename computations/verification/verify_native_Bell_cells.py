"""Finite exact Fejer, Stinespring, Bell, and flat/nonflat state checks."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
from fractions import Fraction as F
import json, math
import numpy as np


def run():
    if not __debug__: raise RuntimeError('unoptimized verification required')
    def ck(x):
        if not x: raise AssertionError('Bell cell control')
    rng=np.random.default_rng(515366);cs=Counter();mx=0.;last=2.;lz=0.
    for M in range(2,168):
        vals=[(M-h)**2+h*h for h in range(M)];cc=np.array(vals)/(M**4)
        O=np.fft.fft(cc); ck(abs(O.imag).max()<2e-15)
        ck(F(sum((M-abs(k))**2 for k in range(-M+1,M)),M**4)==F(2*M*M+1,3*M**3));cs['exact_diagonal_Parseval']+=1
        ak=[]
        for h in range(M):
            ck(2*vals[h]-vals[(h-1)%M]-vals[(h+1)%M]==-4+4*M*(h==0));cs['exact_laplacian_coefficients']+=1
            A=(2*M*M+1)/(3*M**3) if h==0 else 1/(M**3*math.sin(math.pi*h/M)**2)
            ck(abs(O[h].real-A)<2e-14);cs['offset_DFT_formulas']+=1
            r=h if h<=M//2 else h-M;ak.append((r,M*A));
            if r:ck(M*A<=(1+1e-12)/(4*r*r))
        ck(abs(sum(a for _,a in ak)-1)<1e-12)
        if M in (2,4,8,16,32,64,128):
            c=lambda n: 2/3 if n==0 else 1/(math.pi*n)**2
            L=sum(abs(a-c(r)) for r,a in ak)+1-sum(c(r) for r,a in ak);ck(L<last);last=L
    for M in (2,3,4,5):
        L=3*M+1; ts=np.arange(L)/L;jj=np.arange(M);H=np.array([abs(np.exp(2j*np.pi*(ts[:,None]-a/M)*jj).mean(axis=1))**2 for a in range(M)])
        ck(np.max(abs(H.sum(axis=0)-1))<2e-14)
        cells=np.array([np.outer(x,y).ravel() for x in H for y in H]);gd=cells@cells.T/(L*L)
        kk=np.array([(2*M*M+1)/(3*M**3) if a==0 else 1/(M**3*math.sin(math.pi*a/M)**2) for a in range(M)])
        ref=np.array([[kk[(a//M-b//M)%M]*kk[(a%M-b%M)%M] for b in range(M*M)] for a in range(M*M)])
        ck(np.max(abs(gd-ref))<2e-14 and abs(ref.sum()-1)<2e-14);cs['exact_quadrature_pair_cells']+=M**4
        d=6;Q=np.linalg.qr(rng.normal(size=(L*L,d))+1j*rng.normal(size=(L*L,d)))[0];C=[Q.conj().T@(h[:,None]*Q) for h in cells];O=np.eye(d).reshape(-1)/np.sqrt(d)
        ck(np.linalg.norm(sum(C)-np.eye(d))<2e-13)
        j=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));J=(j+j.conj().T)/2;en=[]
        for v,h in zip(C,cells): en.append(np.trace(Q.conj().T@((h*h)[:,None]*Q)-v@v).real/d)
        for ai,(a,h) in enumerate(zip(C,cells)):
            for bi,(b,g) in enumerate(zip(C,cells)):
                bell=O.conj()@np.kron(J@a,b.conj())@O;target=np.trace(J@a@b)/d;ck(abs(bell-target)<2e-14)
                alt=Q.conj().T@((h*g)[:,None]*Q)-a@b;v=np.linalg.norm(alt,'nuc')/d;bound=math.sqrt(max(0,en[ai]*en[bi]));ck(v<=bound+2e-14)
                if bound:mx=max(mx,v/bound)
                cs['entangled_Stinespring_product_defects']+=1;cs['genuinely_complex_weighted_cell_pairs']+=abs(bell.imag)>1e-9
    for d in (3,5,7):
        J0=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));J=(J0+J0.conj().T)/2;ev,v=np.linalg.eigh(J);absJ=(v*abs(ev))@v.conj().T
        for i in range(60):
            a=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));a/=np.linalg.norm(a,2)
            b=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));b/=np.linalg.norm(b,2)
            vec=rng.normal(size=d*d)+1j*rng.normal(size=d*d);vec/=np.linalg.norm(vec)
            if i%2==0:vec=np.linalg.qr(a)[0].ravel()/math.sqrt(d)
            R=vec.reshape(d,d);rho=R@R.conj().T;delta=np.linalg.norm(rho-np.eye(d)/d,'nuc')
            val=vec.conj()@np.kron(J@a,b)@vec;est=np.linalg.norm(J,'nuc')/d+delta*np.linalg.norm(J,2)
            ck(abs(val)<=est+1e-12);cs['flat_or_nonflat_polar_marginals']+=1
    ck(cs['genuinely_complex_weighted_cell_pairs']>0)
    print(json.dumps({'checks':{k:int(v) for k,v in sorted(cs.items())},'max_trace_product_defect_over_CS':round(mx,12),'offset_l1_distance_M128':round(last,12)},sort_keys=True,indent=2))
if __name__=='__main__':run()
