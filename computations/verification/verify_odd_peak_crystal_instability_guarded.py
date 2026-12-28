#!/usr/bin/env python3
"""Independent finite constructions from secular polynomials and actual high-band traces; no true native-spectrum simulation."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import json
from collections import Counter
from fractions import Fraction as F
from math import comb
import numpy as np
c=Counter(); last={}
def ck(b,k):
    if not b: raise ValueError(k)
    c[k]+=1
def moment(e): assert e%2==0; return F(comb(e,e//2),2**e)
def law(p,a):
    return 16*(9*a*a*moment(2*p)-24*a**4*moment(4*p)+16*a**6*moment(6*p))
ck(law(1,F(1,2))==F(41,4),"exact_cosine_energy")
ck(law(3,F(1,2))>F(8,3),"exact_cubed_cosine_energy_bracket")
def tune(p):
    lo=0.0;hi=.5
    for _ in range(90):
        a=(lo+hi)/2
        if law(p,a)>F(8,3):hi=a
        else:lo=a
    return (lo+hi)/2
for n in (2,3,4,5,6,7,8,9,13):
    roots=np.exp(2j*np.pi*(np.arange(n)+0.13*np.cos(.21+np.arange(n)*1.31))/n)
    P=np.poly(roots)[::-1]; ds=np.arange(n+1);Q=(2*ds/n-1)*P
    ys=np.roots(Q[::-1]);ys=np.sort(np.angle(ys)%(2*np.pi))
    ck(np.max(np.abs(np.abs(np.roots(Q[::-1]))-1))<5e-12,"true_dephased_derivative_roots_on_circle")
    for y in ys:
        ck(abs(np.sum(1/np.tan((y-np.angle(roots))/2)))<1e-10,"independent_peak_condition")
    if n%2:
        rec=Q*n/(2*ds-n)
        ck(np.max(abs(rec-P))<3e-14 and abs(np.min(abs(2*ds/n-1))-1/n)<1e-14,"exact_odd_inverse_and_condition")
    else:
        ck(Q[n//2]==0 and max(abs((2*ds/n-1)*(P+np.eye(n+1)[n//2])-Q))<3e-14,"even_middle_slot_lost_negative_control")
def run(n,p,a):
    j=np.arange(n,dtype=float);sign=(-1.)**j
    def h(s):return a*np.cos(np.pi*s)**p
    def dh(s):
        return -np.pi*a*p*np.cos(np.pi*s)**(p-1)*np.sin(np.pi*s)
    def ddh(s):
        if p==1:return -np.pi**2*a*np.cos(np.pi*s)
        return a*p*np.pi**2*((p-1)*np.cos(np.pi*s)**(p-2)*np.sin(np.pi*s)**2-np.cos(np.pi*s)**p)
    t=np.ones(n)*.5;b=np.zeros(n)
    for it in range(31):
        t=.5+sign*np.arcsin(h((j+t)/n))/np.pi
        b=sign*np.arcsin(dh((j+b)/n)/(np.pi*n))/np.pi
    x=j+t;y=j+b; gaps=np.diff(np.r_[x,x[0]+n])
    ck(np.max(np.abs(sign*np.cos(np.pi*t)+h(x/n)))<2e-14 and min(gaps)>1-2*np.arcsin(a)/np.pi-1e-11,"true_cell_roots_and_min_gap")
    ck(np.max(np.abs(sign*np.sin(np.pi*b)-dh(y/n)/(np.pi*n)))<2e-14 and max(abs(b))*n<4,"true_peak_stationarity_and_unfolded_clock")
    co=sign*np.cos(np.pi*b); W=(co+h(y/n))/(co-ddh(y/n)/(np.pi**2*n**2))
    ck(abs(sum(W)/n-1)<2e-14 and np.max(np.abs(W-(1+sign*h(j/n))))*n*n<15,"actual_curvature_retains_hidden_envelope")
    coeff=np.zeros(n+1);coeff[0]=coeff[-1]=1
    for k in range(p+1):
        idx=(n+p-2*k)//2;coeff[idx]+=2*a*comb(p,k)/2**p
    if n<=200:
        z=np.exp(2j*np.pi*x/n)
        ck(np.max(np.abs(np.polynomial.polynomial.polyval(z,coeff)))<6e-12,"original_monic_polynomial_at_all_roots")
        for l in range(1,(n-p)//2):
            ck(abs(sum(z**l))<5e-10,"direct_exact_prefix_numerically")
    total=0.
    H=np.arange((5*n)//4,(7*n)//4+2)
    for hs in np.array_split(H, max(1,len(H)//64)):
        w=16*np.maximum(0,1-4*np.abs(hs/n-1.5))**2
        tr=np.exp(2j*np.pi*(hs[:,None]/n)*x[None,:]).sum(1)
        total+=w@(abs(tr/n)**2)
    goal=float(law(p,a))
    # Independent finite packet identity from Newton's sums (not an assumed finite-N rate).
    h={p-2*k:a*comb(p,k)/2**p for k in range(p+1)}
    A={r:3*x for r,x in h.items()}
    for r1,a1 in h.items():
        for r2,a2 in h.items():
            for r3,a3 in h.items():
                rr=r1+r2+r3;A[rr]=A.get(rr,0)-4*a1*a2*a3
    exact=16*sum((1-2*abs(rr)/n)**2*(1+rr**2/(9*n*n))*v*v for rr,v in A.items())
    ck(abs(total-exact)<2e-10,"actual_high_band_raw_trace_vs_exact_Newton_packet")
    return total,max(abs(b)),np.mean(np.abs(gaps-1)<.05)
for p,a in [(1,.5),(1,tune(1)),(3,tune(3))]:
    for n in (41,83,167,331,683,1681):
        val,b,g=run(n,p,a)
        if n==1681:last['p'+str(p)+'a'+format(a,'.6f')]=[round(val,10),round(float(law(p,a)),10),round(b,10),round(g,8)]
for p in (1,3):
    ck(abs(law(p,tune(p))-8/3)<1e-14,"matching_actual_asymptotic_scalar")
obs={p:run(1681,p,tune(p))[2] for p in (1,3)}
for p,g in obs.items():
    expected=2/np.pi*np.arcsin((np.sin(np.pi*.05/2)/tune(p))**(1/p))
    ck(abs(g-expected)<.004,"direct_gap_frequency_matches_shape_specific_law")
ck(obs[3]-obs[1]>.1,"two_different_root_gap_laws_despite_same_limit_scalar")
print(json.dumps({"pass":True,"checks":dict(c),"N1681":[last],"scope":"comparison spectra at odd dimensions; not actual fixed Floquet roots or a proof of local limits"},sort_keys=True))
