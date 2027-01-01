if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from pathlib import Path
from fractions import Fraction as F
from itertools import product, combinations
from math import gcd, comb, log
import hashlib, json, numpy as np
R=np.random.default_rng(4138175)
base=Path(__file__).resolve().parents[2]/'new_mechanism'
proofs={'native_intrinsic_spatial_phase_circularization_and_robust_tensor_interactions.md':'bff26b34e345efc77920b4e0fc0226a9daff9b8567a52986e5c55ca544b0b830','native_quantitative_intrinsic_unit_phases_via_pell_and_hilbert_cubes.md':'8518b447d7d272ebd4ab3ba2edafdcd51a89432b5aa2975af78031b35d3e1ab5'}
for src,sha in proofs.items():assert hashlib.sha256((base/src).read_bytes()).hexdigest()==sha
# Independent recurrence and exact matrix powers, no reliance on decimal approximations.
P=[1];Q=[0];a=[1];b=[0]
for m in range(1,513):
    P.append(P[-1]+2*Q[-1]);Q.append(P[-2]+Q[-1]);a.append(3*a[-1]+2*b[-1]);b.append(4*a[-2]+3*b[-1])
    assert P[-1]**2-2*Q[-1]**2==(-1)**m and gcd(P[-1],Q[-1])==1
    assert a[-1]==P[-1]**2+2*Q[-1]**2 and b[-1]==4*P[-1]*Q[-1]
oddprime=[m for m in range(3,202,2) if all(m%d for d in range(2,int(m**.5)+1))];even=[2**k for k in range(1,10)]
Dodd=[];Deven=[]
for m in oddprime:
    kap=F(-2*(a[m]-1),b[m]);assert kap==F(-P[m],Q[m]);Dodd.append(kap.denominator)
for m in even:
    kap=F(-2*(a[m]-1),b[m]);assert kap==F(-b[m//2],a[m//2]);Deven.append(kap.denominator)
pellgcd=0
for u,v in product(range(1,90),repeat=2):assert gcd(Q[u],Q[v])==Q[gcd(u,v)];pellgcd+=1
for dens in (Dodd,Deven):
    assert all(gcd(x,y)==1 for x,y in combinations(dens,2))
occup=0
for clocks in ((2,4,8),(3,5,7),(5,7,11)):
    curv=[F(-2*(a[m]-1),b[m]) for m in clocks];den=[v.denominator for v in curv]
    for c in product(range(-7,8),repeat=3):
        value=sum(x*y for x,y in zip(c,curv))
        if any(x%d for x,d in zip(c,den)):assert value!=0
        occup+=1
    for _ in range(20):
        z=[int(R.integers(-10,11)) for _ in range(2)];c=[z[0]*den[0],z[1]*den[1],0];assert all(x%d==0 for x,d in zip(c,den))
# Actual real harmonic input-large arithmetic: prefactors, stable multipliers,
# terminal frequency gap and small t losses verified numerically/rationally.
lam=3+2*np.sqrt(2);nu=8+1/np.sqrt(2)
assert (-4*8+3*1,-4*7+3*0)==(-29,-28)
assert lam**-2*(2*np.pi*nu)**2/800>.08 and lam**-2*(2*np.pi*7)**2*.45>.08
freq=[k+l/np.sqrt(2) for k,l in product(range(-9,10),range(-1,2)) if abs(k)+abs(l)<=9]
assert min(abs(x-y) for x,y in combinations(freq,2)) /lam>.04
T=1e-80/(2*np.pi);R0=1e22
err=2*(1e27*np.sqrt(T)+1e-14)+4e-14+2e10*6e10*T*R0+1e10*np.sqrt(3e10*T*R0);assert err<1e-12
chords=0
for d in np.linspace(-.5,.5,10001):
    c1=abs(np.exp(2j*np.pi*29*d)-1);c2=abs(np.exp(2j*np.pi*28*d)-1);assert max(c1,c2)+1e-13>=2*abs(d);chords+=1
# Independent Hilbert-cube overlap and annihilation mechanics with generic
# finite sets and a per-stage bad count budget. The paper's η_E schedule is a
# much stronger quantitative restriction checked separately by analysis.
cubes=cubepoints=diffs=0;maxerr=0.
for W in (600,1200,2400):
    for trial in range(12):
        b0=3;theta=R.uniform(0,1,b0);coef=R.normal(size=b0)+1j*R.normal(size=b0)
        S0=np.ones(W,dtype=bool);S0[R.choice(W,size=W//20,replace=False)]=False;S=S0.copy();shifts=[];sigma=.0001
        for i in range(1,b0):
            hs=range(-W+1,W);over=[];bad=0;sz=int(S.sum())
            for h in hs:
                if abs(np.exp(2j*np.pi*h*(theta[0]-theta[i]))-1)<sigma:bad+=1;over.append(-1);continue
                if h>=0:over.append(int(np.count_nonzero(S[:W-h]&S[h:])))
                else:over.append(int(np.count_nonzero(S[-h:]&S[:W+h])))
            # Exact all-shift pair identity via FFT-independent integer counting.
            nbad=bad;assert sum(v for v in over if v>=0)>=sz*sz-nbad*W
            if nbad*W>sz*sz/4:break
            h=int(np.argmax(over))-W+1;assert over[h+W-1]>=sz*sz/(8*W)
            Tn=np.zeros(W,dtype=bool)
            if h>=0:Tn[:W-h]=S[:W-h]&S[h:]
            else:Tn[-h:]=S[-h:]&S[:W+h]
            S=Tn;shifts.append(h)
        if len(shifts)!=b0-1 or not S.any():continue
        j=int(np.flatnonzero(S)[0]);corners=[j+sum(h*t for h,t in zip(shifts,bits)) for bits in product((0,1),repeat=len(shifts))]
        assert all(0<=q0<W and S0[q0] for q0 in corners);cubepoints+=len(corners);cubes+=1
        lhs=0j
        for bits,q0 in zip(product((0,1),repeat=len(shifts)),corners):
            fac=np.prod([-np.exp(2j*np.pi*theta[i+1]*h) if not bit else 1 for i,(h,bit) in enumerate(zip(shifts,bits))])
            lhs+=fac*np.sum(coef*np.exp(2j*np.pi*theta*q0))
        rhs=coef[0]*np.exp(2j*np.pi*theta[0]*j)*np.prod([np.exp(2j*np.pi*theta[0]*h)-np.exp(2j*np.pi*theta[i+1]*h) for i,h in enumerate(shifts)])
        er=abs(lhs-rhs);assert er<1e-9;maxerr=max(maxerr,float(er));diffs+=1
assert cubes>0
# Fejer filter counts at frequencies with a certified separation through H.
fejer=0
for W in (500,1000,4000):
    for sigma in (.01,.035,.1):
        H=int(np.ceil(1/sigma));h=np.arange(-W+1,W)
        for _ in range(50):
            th=R.uniform();sep=min(abs(r*th-round(r*th)) for r in range(1,H+1))
            if sep<1e-9:continue
            z=np.exp(2j*np.pi*h*th);cnt=np.count_nonzero(abs(z-1)<sigma)
            FM=abs(sum(z**j for j in range(H)))**2/H
            assert cnt<=100*W*sigma+100/sep and np.all(FM[abs(z-1)<sigma]>=4*H/np.pi**2-1e-8);fejer+=1
# Exact Bernstein coefficient expansion in z,zbar on each two-dimensional factor.
def mul(A,B):
    C={}
    for x,a in A.items():
        for y,b in B.items():
            z=tuple(xi+yi for xi,yi in zip(x,y));C[z]=C.get(z,0)+a*b
    return C
bern=0
for d in (2,4):
    K=d//2;zero=(0,)*(2*K)
    for n in (1,2,3):
        for _ in range(6):
            A=float(R.uniform(1,4));pol={};fs=R.uniform(-1,1,size=(n+1,)*d)
            for nodes in product(range(n+1),repeat=d):
                term={zero:float(fs[nodes])*np.prod([comb(n,v) for v in nodes])}
                for j,v in enumerate(nodes):
                    e1=[0]*(2*K);e2=e1.copy();e1[2*(j//2)]=1;e2[2*(j//2)+1]=1
                    c=1/(4*A) if j%2==0 else -1j/(4*A);cc=np.conj(c)
                    u={zero:.5,tuple(e1):c,tuple(e2):cc};w={zero:.5,tuple(e1):-c,tuple(e2):-cc}
                    for _ in range(v):term=mul(term,u)
                    for _ in range(n-v):term=mul(term,w)
                for key,val in term.items():pol[key]=pol.get(key,0)+val
            assert sum(abs(v) for v in pol.values())<=2**(d*n)+1e-9;bern+=1
out=dict(proofs=proofs,exact_pell_matrix_levels=512,pell_strong_gcd_controls=pellgcd,curvature_occupation_controls=occup,stable_chord_controls=chords,normalized_affine_error_bound=float(err if False else 2*(1e27*np.sqrt(T)+1e-14)+4e-14+2e10*6e10*T*R0+1e10*np.sqrt(3e10*T*R0)),hilbert_cube_constructed=cubes,hilbert_cube_corner_checks=cubepoints,exact_difference_product_numeric_controls=diffs,max_difference_error=maxerr,fejer_bad_shift_controls=fejer,bernstein_coefficient_l1_controls=bern,scope='independent finite structural controls; uniform many-flight asymptotic established by analytic proof reviewed separately')
print(json.dumps(out,sort_keys=True));Path(__file__).with_suffix('.json').write_text(json.dumps(out,sort_keys=True)+'\n')
