#!/usr/bin/env python3
"""Exact prefix-free sparse surgery, all-origin and all-date controls; no claim about asymptotic native energy."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if sys.flags.optimize:raise SystemExit('refusing disabled assertions')
import math,itertools,collections,json
from fractions import Fraction as Q
import numpy as np
rng=np.random.default_rng(4130);c=collections.Counter()
def near_arc(x,R):
    n=len(x);X=sorted(x);X=X+[x+1 for x in X]
    d=[X[i+R-1]-X[i] for i in range(n)]
    assert sum(d)==R-1 and min(d)<=Q(R-1,n)
    i=d.index(min(d));return X[i:i+R],d[i]
def unionlen(intervals):
    v=sorted([c for a,b in intervals for c in (([(a,b)] if 0<=a else [(0,b),(a+1,1)]))])
    end=Q(0);t=Q(0)
    for a,b in v:
        t+=max(0,b-max(end,a));end=max(end,b)
    return t
def exact_surgery():
    for n in (17,29,53,113,211):
        X=[Q(int(rng.integers(0,20*n)),20*n) for _ in range(n)]
        for R in range(3,min(n,24)):
            sel,d=near_arc(X,R);mu=sum(sel)/R;s=math.ceil(math.sqrt(R));r=R-s
            for z in (-1,Q(-1,5),0,Q(2,7),1):
                phi=z*Q(s,8*n);Y=[mu+phi]*r+[mu-r*phi/s]*s
                assert sum(Y)==sum(sel)
                assert max(abs(x-y) for x,y in zip(sel,Y))<=Q(2*R,n);c['exact_determinant_and_arc']+=1
                A=Q(3,8);ints=[]
                for x in sel+Y:
                    v=x%1;ints.append((v-A/n,v))
                assert unionlen(ints)<=min(1,2*A*R/n)
                c['exact_common_origin_hit_bounds']+=1
                xx=np.array(sel,dtype=float);yy=np.array(Y,dtype=float)
                for m in (-90001,-2,1,4,27003):
                    z=np.exp(2j*np.pi*m*yy)-np.exp(2j*np.pi*m*xx)
                    assert np.dot(z,z.conj()).real/n<=4*R/n+1e-13
                    assert np.dot(z,z.conj()).real/n<=(4*np.pi*m)**2*(R/n)**3+1e-12
                    c['all_clock_and_cubic_anchor']+=1
    # Character restrictions on the selected codimension-one determinant plane.
    for n in (3,4,5,6):
        for v in itertools.product((-1,0,1),repeat=n):
            if sum(v):continue
            for R in range(2,n+1):
                delta=[v[j]-v[0] for j in range(1,R)]
                assert (max([abs(x) for x in delta])==0)==(len(set(v[:R]))==1)
                c['determinant_charge_avoidance']+=1
def energy_controls():
    def sinc(t):return np.sinc(t/np.pi)
    for n in (37,91,251,631):
        for R in (9,18,31):
            s=math.ceil(math.sqrt(R));r=R-s
            for m in range(math.ceil(1.25*n),math.floor(1.75*n)+1,3):
                x=m*s/n;phase=np.exp(1j*m*.773)
                # Full averaged squared norm evaluated exactly as three pair covariances.
                avg1=r*phase*sinc(x);avg2=s*phase*sinc(r/s*x)
                cross=2*r*s*sinc((1+r/s)*x)
                for b in (-avg1,-avg1-avg2,(-.7+1.6j)*r):
                    e=abs(b)**2+r*r+s*s+2*np.real(np.conj(b)*(avg1+avg2))+cross
                    lb=max(0,r*math.sqrt(max(0,1-sinc(x)**2))-s)**2
                    assert e+1e-10>=lb;c['adversarial_untouched_traces']+=1
    rec=[]
    for n in (257,1021,4099,16411,65537):
        R=int(np.sqrt(n));s=math.ceil(math.sqrt(R));r=R-s
        mm=np.arange(math.ceil(5*n/4),math.floor(7*n/4)+1);w=16*np.maximum(0,1-4*np.abs(mm/n-1.5))**2
        old=np.sin(np.pi*mm*R/n)/np.sin(np.pi*mm/n)
        ans=[]
        for t in np.linspace(-1,1,61):
            phi=t*s/n;new=-old+r*np.exp(1j*mm*phi)+s*np.exp(-1j*mm*r/s*phi)
            ans.append(np.sum(w*abs(new)**2)/n**2)
        # Comparison energies are evaluated directly for 61 shared placements.
        best=max(ans);assert best>.70*8/3*R**2/n
        rec.append(dict(n=n,R=R,unmodified=0,best_shared_phi_energy=round(best,9),scaled_by_N_over_R2=round(best*n/R**2,9)))
        c['complete_weighted_common_placements']+=len(ans)
    return rec
def marks():
    for n,R in ((7,2),(11,4),(17,6),(23,3)):
        la=np.arange(n)%5;z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        H=np.linalg.qr(z)[0];x=rng.random(n);y=x.copy();y[:R]=np.mean(x[:R]);pt=np.array(la[:,None]-la[None,:])%5
        for m in (1,4,19,37,177):
            U=(H*np.exp(2j*np.pi*m*x))@H.conj().T;W=(H*np.exp(2j*np.pi*m*y))@H.conj().T
            ds=np.linalg.norm(U-W)/np.sqrt(n)
            p=lambda Z:np.array([np.sum(abs(Z[pt==t])**2)/n for t in range(5)])
            assert sum(abs(p(U)-p(W)))<=2*ds+1e-12
            a=lambda Z:np.array([[np.linalg.norm(Z[np.ix_(la==i,la==j)])**2 for j in range(5)] for i in range(5)])
            aa,bb=a(U),a(W);c['joint_charge_variation']+=1
            assert np.sum(abs(aa-bb))/n<=2*ds+1e-12
            for k in (2,3,5):
                D=math.ceil(n/5);assert abs(np.sum(aa**k-bb**k))/n<=2*k*D**(k-1)*ds+1e-10
                c['uniform_hard_endpoint_bounds']+=1
def physical():
    n=41;R=8;s=3;r=5
    # Use the exact bare grid (9+4*8=41). Physical U is within 2*41e-80.
    # Eight actual phases in the first nonneutral tooth stay within O(10^-78)
    # of 2pi/5 after one rotation; replacing them as in the theorem keeps that tiny error.
    # Common rotations of the metaplectic normalization drop out of all intensities.
    mm=np.arange(math.ceil(1.25*n),math.floor(1.75*n)+1)
    w=16*np.maximum(0,1-4*abs(mm/n-1.5))**2;z=np.exp(2j*np.pi*mm/5)
    b=np.where(mm%5==0,41,1)-R*z
    cases=[]
    for f in (0.,.25,.7,1.):
        phi=f*s/n;new=b+z*(r*np.exp(1j*mm*phi)+s*np.exp(-1j*mm*r/s*phi))
        cases.append(dict(phi_fraction=f,approx_energy=float(np.sum(w*abs(new)**2)/n**2)))
        c['finite_native_tooth_surgeries']+=1
    assert abs(cases[0]['approx_energy']-60072000/2825761)<5e-14
    return cases
exact_surgery();curves=energy_controls();marks();spot=physical()
print(json.dumps(dict(finite_tests=c,simple_clock_examples=curves,literal_41_tooth_reference=spot,scope='Finite tests; displayed N41 energies approximate the determinant-protected comparator, not a computation of its asymptotic limit.'),sort_keys=True,indent=2))
