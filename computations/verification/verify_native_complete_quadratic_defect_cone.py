#!/usr/bin/env python3
"""Exact finite controls: window-tail subtraction, CP motif realization,
sharp pentagon, actual all-harmonic signed readout with certified Fourier tail."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if sys.flags.optimize:raise SystemExit('refuses disabled assertions')
import math,itertools,collections,json
from fractions import Fraction as Q
import numpy as np
rng=np.random.default_rng(413675);ct=collections.Counter()
def overlap():
    # Physical common origin integrated exactly over chambers between shifted endpoints.
    for P,pts in ((7,[0,0,1,2,4,4,6]),(9,[0,1,2,2,2,2,3,7,8]),(11,[0,1,1,3,4,5,7,7,8,9,10])):
        for T in (Q(3,5),Q(4,3),Q(7,4),Q(11,5)):
            bs=sorted({Q(0),Q(P),*[(Q(x)+t)%P for x in pts for t in (T,-T)]})
            L=2*T;reduced=collections.Counter()
            for a,b in itertools.product(pts,repeat=2):
                for v in (-1,0,1):
                    h=b-a+v*P
                    if abs(h)<L:reduced[h]+=Q(1,P)
            target={h:(1-abs(h)/L)*z for h,z in reduced.items()}
            for K in (0,1,3,6,9,50):
                low,high=collections.Counter(),collections.Counter()
                for l,r in zip(bs,bs[1:]):
                    o=(l+r)/2
                    local=[x+v*P for v in (-1,0,1) for x in pts if -T<=x+v*P-o<T]
                    d=low if len(local)<=K else high
                    for a,b in itertools.product(local,repeat=2):d[b-a]+=(r-l)/(P*L)
                assert set(low)|set(high)==set(target)
                for h in target:
                    assert low[h]+high[h]==target[h] and high[h]>=0
                    ct['exact_stationary_window_truncated_autocorrelations']+=1
                if K==0:assert not low
                if K==50:assert not high
def motif():
    # Fully independent direct coefficient count on line segments, not periodicized matrices.
    for q in range(2,13):
        for trial in range(5):
            mats=rng.integers(0,5,(2+trial%3,q)); cp=sum(np.outer(a,a) for a in mats)
            c=[Q(sum(int(cp[j,(j+t)%q]) for j in range(q)),q) for t in range(q)]
            circ=np.array([[float(c[(i-j)%q]) for i in range(q)] for j in range(q)])
            assert np.linalg.eigvalsh(circ).min()>-1e-10
            for R in (1,3,11):
                length=q*(2*R+1)
                exact=collections.Counter()
                for a in mats:
                    u=np.tile(a,2*R+1)
                    for n in range(-2*q,2*q+1):
                        val=np.dot(u[:length-abs(n)],u[abs(n):]) if abs(n)<length else 0
                        exact[n]+=int(val)
                for n,val in exact.items():
                    target=c[n%q];v=Q(val,length)
                    # No more than ceil(|n|/q) lost full cells per residue type.
                    assert 0<=target-v<=Q((abs(n)+q-1)//q,2*R+1)*target
                    ct['cyclic_CP_realized_from_finite_positive_motifs']+=1
def pentagon():
    H=np.array([[1 if (i-j)%5 in (0,2,3) else -1 for i in range(5)] for j in range(5)],int)
    for tup in itertools.product(range(7),repeat=5):
        a=np.array(tup,int);t=int(min(tup));p=np.roll(a-t,-(list(tup).index(t)+1))
        assert p[-1]==0
        direct=int(a@H@a);terms=int((p[0]+p[2]-p[1]-p[3])**2+4*p[0]*p[3]+2*t*p.sum()+5*t*t)
        assert direct==terms and direct>=0;ct['integer_positive_pentagon_and_SOS']+=1
    for b in (Q(0),Q(1,9),Q(1,2),Q(51,100),Q(3,5),Q(62,100),Q(1)):
        c=[Q(1),b,Q(0),Q(0),b]
        M=np.array([[float(c[(i-j)%5]) for i in range(5)] for j in range(5)])
        f=np.fft.fft(np.array(c,float)).real
        assert np.allclose(np.sort(f),np.linalg.eigvalsh(M),rtol=0,atol=2e-14)
        thresholded=(float(b)<=((math.sqrt(5)-1)/2))
        assert (f.min()>=-1e-14)==thresholded
        exact=sum(Q(int(H[i,j]))*c[(i-j)%5] for i,j in itertools.product(range(5),repeat=2))
        assert exact==5-10*b and (exact>=0)==(b<=Q(1,2))
        if b<=Q(1,2):
            single=np.array([1,0,0,0,0]);near=np.array([1,1,0,0,0])
            cert=np.array([float(1-2*b)*single.dot(np.roll(single,t))+float(b)*near.dot(np.roll(near,t)) for t in range(5)])
            assert np.max(abs(cert-np.array(c,float)))<1e-15
        ct['exact_pentagon_thresholds']+=1
    assert (3*3*5)<(10-3)**2 and sum(H[i,j]*(Q(1) if i==j else Q(3,5) if (i-j)%5 in (1,4) else Q(0)) for i,j in itertools.product(range(5),repeat=2))==-1
def exact_cloud():
    # Plant O(sqrt(P)) atoms in a removed interval from an otherwise exact shifted lattice.
    # This construction isolates the normalized autocorrelation of a weighted cloud in every fixed compact.
    a={0:2,2:1,5:1};defect={h:sum(v*a.get(z+h,0) for z,v in a.items()) for h in range(-10,11)}
    table=[]
    for b in (11,23,41,79,127,211):
        P=b*b;k=b*sum(a.values());counts=np.ones(P,dtype=np.int64);counts[:k]=0
        for t,v in a.items():counts[k//2+t]+=b*v
        assert sum(counts)==P
        for h in range(-10,11):
            actual=Q(int(counts.dot(np.roll(counts,h))),P)
            expected=Q(1)+defect[h]-Q(k+abs(h),P)
            assert actual==expected;ct['exact_sparse_all_displacement_cones']+=1
        table.append([P,str(Q(int(counts.dot(counts)),P)),str(Q(1+defect[0]))])
    # Deterministic nonergodic mixture: empty lattice with weight 1/2 or density-two lattice with weight 1/2.
    for L in (11,19,37,71,131):
        occ=np.r_[np.ones(2*L,dtype=int),np.zeros(2*L,dtype=int)]
        for h in range(-10,11):
            actual=Q(int(occ.dot(np.roll(occ,h))),2*L)
            assert actual==1-Q(abs(h),2*L);ct['nonergodic_intensity_mixture_pair_targets']+=1
    return table
def signed_frequency():
    H=np.array([[1 if (i-j)%5 in (0,2,3) else -1 for i in range(5)] for j in range(5)])
    def hm(t):return abs(np.exp(2j*np.pi*np.outer(t,np.arange(5))).sum(axis=1))**2-4*(4*np.cos(2*np.pi*t)+np.cos(8*np.pi*t))
    assert abs(hm(np.array([0]))[0]-5)<1e-14 and hm(np.array([.2]))[0]<-6
    maxerr=0.
    for N in (5,7,11,17,29):
        for trial in range(6):
            w=(.31,.53,.78)[trial%3];pts=rng.uniform(0,N,N)
            if trial%3==1:pts[:N//2]=pts[0]
            if trial%3==2:pts=np.arange(N,dtype=float)
            B=sorted({0.,float(N),*[(x-j+t)%N for x in pts for j in range(5) for t in (-w,0,w)]})
            def at(x):
                ds=(pts[:,None]-np.arange(5)[None,:]-x+N/2)%N-N/2
                y=np.maximum(0,1-np.abs(ds)/w).sum(axis=0)
                v=float(y@H@y)
                assert v>=-1e-13
                return v
            # Piecewise linear local counts give an exact quadratic integrand per origin chamber.
            spatial=sum((r-l)*(at(l)+4*at((l+r)/2)+at(r))/(6*N) for l,r in zip(B,B[1:]))
            R=350;h=np.arange(-R*N,R*N+1);t=h/N
            p=np.exp(2j*np.pi*np.outer(t,pts)).mean(axis=1)
            freq=sum(w*w*np.sinc(w*t)**4*hm(t)*abs(p)**2)
            err=abs(spatial-freq);maxerr=max(maxerr,err)
            # |sum H_ij exp(...)| <=25 and normalized raw trace <=1 at every omitted signed date.
            bound=50*N/(3*math.pi**4*w*w*R**3)
            assert err<=bound+2e-12
            ct['all_harmonic_signed_native_readout_controls']+=1;ct['signed_phase_origin_chambers']+=len(B)-1
    return maxerr
def main():
    overlap();motif();pentagon();v=exact_cloud();e=signed_frequency()
    print(json.dumps({'status':'PASS','finite_counts':dict(sorted(ct.items())),'sparse_cloud_exact_zero_displacement_to_target':v,'max_signed_readout_error':float(f'{e:.3g}'),'three_fifths_pentagon':'-1','three_fifths_least_PSD_eigenvalue':round(1-3*(1+math.sqrt(5))/10,12),'signed_multiplier_at_one_fifth':round(-20*math.cos(2*math.pi/5),12),'scope':'Finite algebra and examples; no native limiting profile asserted.'},indent=2,sort_keys=True))
if __name__=='__main__':main()
