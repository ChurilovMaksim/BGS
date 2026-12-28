#!/usr/bin/env python3
"""Finite guards on native multipliers, closing a true cat orbit, cusp scale ordering, and exact-grid coherent POVM."""
if not __debug__:raise RuntimeError('Optimized verification forbidden.')
import itertools,math,json
import mpmath as mp
import numpy as np
from fractions import Fraction as F
def need(t,s):
    if not t:raise ValueError(s)
def fixed():
    k=2*mp.pi*mp.mpf('1e-80');H=list(map(mp.mpf,['-19.606','-19.594','24.306','24.894']))
    mus=[(v+mp.sqrt(v*v-4))/2 for h in H if (v:=6-4*k*h)>2];chi=list(map(mp.log,mus))
    a=[max(chi)/x for x in chi if x!=max(chi)]
    need(len(a)==3 and all(5<u<6 for u in mus) and all(1<x<2 for x in a),'literal rail separation')
    min_gap=min(x-1 for x in a);beta=(1+1/min(a))/4
    need(beta<mp.mpf('.5') and 2*beta*min(a)>1,'nonempty mesoscopic interval')
    # Evaluate relative powers in log scale even at the literal tiny coupling.
    log_r=-10**86;count=0
    for b in a:
        need((b-1)*log_r < -1 and (2-b)*log_r < -100,'two distinct Taylor scales');count+=1
    return {'native_ratio_leading_1_excess_min':mp.nstr(min_gap,12),'mesoscopic_beta_leading_half_minus':mp.nstr(mp.mpf('.5')-beta,12),'separated_arms':count}
def matmul(a,b):
    return [[sum(a[i][l]*b[l][j] for l in range(2)) for j in range(2)] for i in range(2)]
def powM(a,n):
    b=[[1,0],[0,1]]
    while n:
        if n%2:b=matmul(b,a)
        a=matmul(a,a);n//=2
    return b
def closings():
    A=[[3,4],[2,3]];lam=3+2*mp.sqrt(2);invlam=1/lam;I=mp.eye(2);matrix=mp.matrix(A);P=(matrix-invlam*I)/(lam-invlam);qq=0
    for iv in [(1,0),(0,1),(3,-5),(-1,4),(2,2)]:
        v=P*mp.matrix(iv)
        for t in [4,7,10,15,20,30,40]:
            y=v/lam**t;B=powM(A,2*t);M=[[B[i][j]-int(i==j) for j in range(2)] for i in range(2)]
            diff=mp.matrix(M)*y;z=[int(mp.nint(c)) for c in diff];e=diff-mp.matrix(z)
            det=M[0][0]*M[1][1]-M[0][1]*M[1][0]
            yp=[F(M[1][1]*z[0]-M[0][1]*z[1],det),F(M[0][0]*z[1]-M[1][0]*z[0],det)]
            need(all(sum(M[i][j]*yp[j] for j in range(2))==z[i] for i in range(2)),'exact closed return')
            ypf=mp.matrix([mp.mpf(x.numerator)/x.denominator for x in yp])
            for j in range(2*t+1):
                err=mp.matrix(powM(A,j))*(ypf-y)
                need(mp.norm(err)<5*mp.norm(e)+mp.mpf('1e-110'),'all interior points of exact true closure');qq+=1
            cen=mp.matrix(powM(A,t))*ypf;need(mp.norm(cen-v)<40*lam**(-t),'middle point converges')
    return qq
def frame():
    rng=np.random.default_rng(815);total=cells=0
    for n in [3,5,7,9,11]:
        g=rng.normal(size=n)+1j*rng.normal(size=n);g/=np.linalg.norm(g);x=np.arange(n);z=np.exp(2j*np.pi*x/n)
        rows=[np.roll(g,b)*z**a for a,b in itertools.product(range(n),repeat=2)]
        WW=np.array(rows).T; need(np.linalg.norm(WW@WW.conj().T/n-np.eye(n))<2e-13,'true exact-grid Weyl normalization')
        coords=np.array(list(itertools.product(range(n),repeat=2)))/n
        for cent in [(0,0),(.11,.29),(.71,.96)]:
            v=(coords-cent+.5)%1-.5
            for R in [0,.001,1/n,.14,.21]:
                pts=np.sum(v*v,axis=1)<=R**2+1e-14;k=int(sum(pts));q=WW[:,pts]@WW[:,pts].conj().T/n
                need(np.linalg.norm(q,2)<=k/n+1e-13 and k<=(2*n*R+2)**2,'arbitrary state disk effect');total+=1;cells+=k
    return total,cells
def main():
    mp.mp.dps=200;f=fixed();c=closings();q,pts=frame()
    print(json.dumps(dict(status='PASS',literal_multiplier_checks=f,exact_hyperbolic_closed_orbit_interior_tests=c,weyl_husimi_effects=q,enumerated_disk_vertices=pts,scope='Finite calculations; no numerical evidence substituted for dense geometry, a temporal quantum projector, or spectral-radius decay.'),indent=2,sort_keys=True))
if __name__=='__main__':main()
