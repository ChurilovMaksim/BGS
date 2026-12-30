#!/usr/bin/env python3
"""Finite controls for resonant diffraction/occupation, including independent direct phase integration."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if sys.flags.optimize:raise SystemExit('refuses disabled assertions')
import math,itertools,collections,json
from fractions import Fraction as Q
import numpy as np
from scipy.special import jv
import mpmath as mp
ct=collections.Counter();rng=np.random.default_rng(413671);mp.mp.dps=70
def w(t):return 16*np.maximum(0,1-4*np.abs(t-1.5))**2
def qweight(t):return 16*max(Q(0),1-4*abs(t-Q(3,2)))**2
def common_origin():
    maxerr=0
    for N in (5,7,9,13,17,23,41):
        k=(3*N-1)//2
        for trial in range(7):
            theta=rng.uniform(-np.pi,np.pi,N)
            if trial%3==1:theta[:N//3]=theta[0]
            if trial%3==2:theta=2*np.pi*np.arange(N)/N
            ms=np.arange((5*N+3)//4,7*N//4+1);t=ms/N
            for s in (.05,.1,.4):
                # Integrate the original deformed power sum at one true phase, not its individual sidebands.
                angles=2*np.pi*(np.arange(127)+.64)/127
                shaken=theta[:,None]+2*s/N*np.cos(k*theta[:,None]+k*angles[None,:])
                pd=np.exp(1j*ms[:,None,None]*shaken[None,:,:]).sum(axis=1)/N
                direct=np.sum(w(t)*np.mean(np.abs(pd)**2,axis=1))
                via=np.zeros(len(ms));power0=np.exp(1j*ms[:,None]*theta).sum(axis=1)/N
                for j in range(-18,19):
                    powj=np.exp(1j*(ms+j*k)[:,None]*theta[None,:]).sum(axis=1)/N
                    via+=jv(j,2*s*t)**2*abs(powj)**2
                diff=abs(direct-w(t)@via)
                assert diff<4e-11 and w(t)@via>=np.min(jv(0,2*s*t)**2)*(w(t)@(abs(power0)**2))-1e-12
                maxerr=max(maxerr,diff);ct['complete_Heisenberg_phase_cycles']+=1
                ct['original_deformed_calendar_dates']+=len(ms);ct['quadrature_angle_rows']+=len(angles)
    return maxerr
def target():
    s=mp.mpf('.1');q=mp.mpf;cen=q('1.5')
    ww=lambda t:16*(1-4*abs(t-cen))**2
    jet=16*mp.besselj(1,3*s)**2
    mass=mp.quad(lambda t:ww(t)*(1-mp.besselj(1,2*s*t)**2*(1-abs(t-cen))),[q('1.25'),cen,q('1.75')])
    ordinary=mp.quad(ww,[q('1.25'),cen,q('1.75')])
    assert abs(ordinary-mp.mpf(8)/3)<mp.mpf('1e-65')
    explicit=jet+mass
    # Finite CUE expectations: E|Tr V^h|^2=min(|h|,N) for nonzero h and N^2 at zero.
    vals=[]
    for N in (13,41,97,389,1553,6203,24809,99223):
        k=(3*N-1)//2;ms=np.arange((5*N+3)//4,7*N//4+1);t=ms/N;v=np.zeros(len(t))
        for j in range(-12,13):
            h=np.abs(ms+j*k);v+=jv(j,.2*t)**2*np.where(h==0,1.,np.minimum(h,N)/N**2)
        score=float(w(t)@v)
        assert abs(score-float(explicit))<19/N
        vals.append([N,round(score,12)]);ct['whole_CUE_calibrations']+=1
    assert vals[-1][1]>vals[0][1] and abs(vals[-1][1]-float(explicit))<2e-5
    for n in range(1001):
        a=Q(11,40)+(Q(13,40)-Q(11,40))*n/1000
        assert a/2-a**3/16>Q(1,8) and (1-a*a/4)**2>Q(9,10)
        ct['exact_low_frequency_and_target_floor']+=1
    # Literal N=41: full bare power profile, exact perturbation inequality at actual tau.
    N=41;k=(3*N-1)//2;bareB=mp.mpf(0);bareV=Q(0);err=mp.mpf(0)
    for m in range(2*N):
        t=Q(m,N);wwf=qweight(t)
        if not wwf:continue
        z=2*s*m/N;a=q(wwf.numerator)/wwf.denominator
        bareV+=wwf*(1 if m%5==0 else Q(1,N*N))
        bareB+=a*sum(mp.besselj(j,z)**2*(1 if (m+j*k)%5==0 else q(1)/N**2) for j in range(-31,32))
        # sum j^2 J_j(z)^2=z^2/2; a normalized h-trace changes by <=|h|*2N*tau.
        err+=a*4*N*q('1e-80')*(m+k*abs(z)/mp.sqrt(2))
    assert err<q('1e-73') and bareV==Q(60072000,2825761)
    return {'sine_target':mp.nstr(explicit,39),'zero_frequency_witness_mass':mp.nstr(jet,39),'finite_CUE_values':vals,'literal_N41_cycle_vs_bare_error_lt':'1e-73','N41_bare_cycle':mp.nstr(bareB,39),'N41_bare_undeformed':str(bareV)}
def planted():
    # psi=sin(pi x)^2/(pi x)^2; its modulations have compact triangular spatial Fourier transforms.
    # P=b^3, L=b, m=b^2; compute both sides exactly with ordinary pair differences.
    for b in (3,5,7,9,15,23,41):
        B=b*b;P=b**3
        for v in range(0,min(6,b-1)):
            sm=sum((B-abs(d))*max(Q(0),1-abs(Q(d,b)-v)) for d in range(-B+1,B))
            target=Q(1)- (Q(b*b-1,3*b**3) if v==0 else Q(v,b))
            assert sm/P==target
            ct['all_ordered_pair_contributions']+=B*B;ct['exact_diffracted_modulated_tent_probes']+=1
    # Large-level mathematically exact punctured test (1-cos(2 pi v x))*sinc(x)^2.
    for n in (1,2,4,8,16,32,64):
        b=41**n;m=b*b
        for v in (1,2,3,7,11,17,29):
            q0=1-Q(b*b-1,3*b**3);qv=1-Q(v,b)
            assert 0<q0-qv<=Q(v,b) and 1-Q(1,3*b)<=q0<1
            ct['pure_DC_atom_exact_tower_asymptotics']+=1
    # Direct actual finite grid kernel on the full Heisenberg band, with/without shifted readout.
    table=[]
    for b in (9,17,29,53,81,101,181):
        P=b**3;L=b;M=b*b;k=(3*P-1)//2;v=bb=0.
        def frac(h):
            x=h/P
            return M/P*np.sinc(L*x)/np.sinc(L*x/M)
        low=(5*P+3)//4;hi=7*P//4+1
        for start in range(low,hi,40000):
            ms=np.arange(start,min(hi,start+40000));t=ms/P
            v+=float(np.dot(w(t),frac(ms)**2));fr=np.zeros_like(t)
            for j in range(-5,6):
                fr+=jv(j,.2*t)**2*frac(ms+j*k)**2
            bb+=float(np.dot(w(t),fr))
        assert v<1/b and abs(bb-16*jv(1,.3)**2)<6/b
        f=(L-1)/P*(M/L-1)**2;assert f>.5 and f<1
        table.append([b,round(v,11),round(bb,11),round(f,9)])
        ct['direct_canonical_slab_frequencies']+=hi-low
    assert table[-1][1]<.002 and abs(table[-1][2]-16*jv(1,.3)**2)<.011
    return table
def interpolate(target):
    H=len(target);pts=[];nq=[];fixed_target=np.exp(.779j)
    for h in range(1,H+1):
        residual=target[h-1]-sum(z**h for z in pts);z=residual/h;q=int(abs(z)/2)+3
        a=rng.uniform(-1,1,q)+1j*rng.uniform(-1,1,q);a-=a.mean()
        zs=z/q+(2-abs(z)/q)/12*a
        assert max(abs(zs))<2 and min(abs(zs))>0
        old=np.array(pts);new=[]
        for zh in zs:
            d=math.acos(abs(zh)/2);th=np.angle(zh)
            for s in (-1,1):
                new.extend(np.exp(1j*((th+s*d)+2*np.pi*np.arange(h))/h))
        nw=np.array(new);pts.extend(nw); npts=len(new);nq.append(npts)
        assert npts<=abs(residual)+6*h+1e-10
        assert abs(sum(nw**h)-residual)<1e-9
        for j in range(1,h):
            assert abs(sum(nw**j))<1e-9;ct['triangular_exact_prefix_zero_checks']+=1
        assert abs(sum(t**h for t in pts)-target[h-1])<1e-9
    d1=H+1;d2=H+8
    for ang in [.371,.724,1.078]:
        beta=(np.angle(fixed_target/np.prod(pts))-np.pi*(d1+d2-2)-d1*ang)/d2
        fillers=np.r_[np.exp(1j*(ang+2*np.pi*np.arange(d1)/d1)),np.exp(1j*(beta+2*np.pi*np.arange(d2)/d2))]
        allp=np.r_[pts,fillers];gaps=np.diff(np.r_[np.sort(np.angle(allp)),np.sort(np.angle(allp))[0]+2*np.pi])
        if gaps.min()>1e-9:break
    assert gaps.min()>1e-9 and abs(np.prod(allp)-fixed_target)<1e-9
    for j in range(1,H+1):
        assert abs(sum(allp**j)-target[j-1])<2e-8;ct['full_prefix_after_determinant_and_simple_fill']+=1
    ct['simple_determinant_realizations']+=1
def surgery():
    # These are genuine complex bare N=41 targets in the specified raw kernel; the mathematical argument also permits exact native traces.
    x=np.arange(41,dtype=int);a=x[:,None];b=x[None,:]
    phase=(-pow(8,-1,41)*(3*a*a-2*a*b+3*b*b))%41
    M=np.exp(2j*np.pi*phase/41)/np.sqrt(41);V=np.eye(41)
    tar=[]
    for h in range(15):V=V@M;tar.append(np.trace(V))
    interpolate(tar)
    for H in range(2,17):
        for trial in range(3):
            tar=(rng.uniform(-1,1,H)+1j*rng.uniform(-1,1,H))*(2+9*trial)
            if trial==0:tar[:]=0
            interpolate(tar)
    for h in range(1,6001):
        div={z for j in range(1,int(math.sqrt(h))+1) if h%j==0 for z in (j,h//j) if z<h}
        assert 20*sum(d*d for d in div)<13*h*h;ct['exact_reservoir_divisor_bounds']+=1
    # Exact support of a replicated base pattern at frequencies divisible by J.
    for J,D in itertools.product((3,5,7,11,17),(5,9)):
        base=rng.uniform(-np.pi,np.pi,D);pts=(base[:,None]+2*np.pi*np.arange(J)[None,:])/J
        for h in range(-2*J,2*J+1):
            t=np.exp(1j*h*pts).sum()
            target=J*np.exp(1j*(h//J)*base).sum() if h%J==0 else 0
            assert abs(t-target)<8e-13;ct['exact_repeated_cell_frequency_alias']+=1
def main():
    err=common_origin();constants=target();slab=planted();surgery()
    print(json.dumps({'status':'PASS','finite_counts':dict(sorted(ct.items())),'max_direct_phase_cycle_error':float(f'{err:.4g}'),'calibration':constants,'slab_b_V_B_tailfloor':slab,'scope':'Finite algebra and controls, not asymptotic evaluation of the literal propagator.'},indent=2,sort_keys=True))
if __name__=='__main__':main()
