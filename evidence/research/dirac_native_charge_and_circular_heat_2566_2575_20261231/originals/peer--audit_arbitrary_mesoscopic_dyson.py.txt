"""Externally independent tests of numerical geometry/finite heat, not of an asymptotic conclusion."""
from collections import Counter
import json
from math import comb,exp,pi,sqrt
import mpmath as mp
import numpy as np
from scipy.optimize import brentq
from scipy.special import eval_genlaguerre, roots_legendre
from scipy.integrate import quad
C=Counter(); M={}
def check(k, ok):
    if not ok: raise AssertionError(k)
    C[k]+=1
def maxerr(k,x):
    M[k]=max(abs(float(x)),M.get(k,0))
def rj(s,b,at,p):
    z=s-at
    den=2*(np.sinh(b/2)**2+np.sin(z/2)**2)
    if np.min(den)==0: raise ValueError('at real pole')
    r=np.dot(p,np.sinh(b)/den); j=np.dot(p,np.sin(z)/den)
    rs=-np.dot(p,np.sinh(b)*np.sin(z)/den**2)
    rb=np.dot(p,(np.cosh(b)*den-np.sinh(b)**2)/den**2)
    return r,j,rs,rb
def bh(s,t,h,at,p):
    def g(b): return b-h-rj(s,b,at,p)[0]*t/2
    if h==0:
        q=2*np.sin((s-at)/2)**2
        if np.min(q)>0 and np.dot(p,1/q)<=2/t: return 0.
    return brentq(g,max(h,1e-14),12.,xtol=5e-15,rtol=1.2e-15)
def theta(s,t,h,at,p):
    b=bh(s,t,h,at,p); r,j,rs,rb=rj(s,b,at,p)
    D=1-t*rb/2; B=t*rs/2
    return s+t*j/2,b,D+B*B/D,D,B
def potential(x,y,at,p): return np.dot(p,0.5*np.log(4*(np.sinh(y/2)**2+np.sin((x-at)/2)**2)))
def realact(x,y,phi,t,at,p): return ((x-phi)**2-y*y)/(2*t)+potential(x,y,at,p)
# Direct genuine normalized unitary group heat moments from Casimir diagonalization
# of the k-cycle: only hooks survive the signed character of the cycle.
mp.mp.dps=100
def hook(N,t,k):
    t=mp.mpf(str(t))
    return float(mp.fsum([(-1)**l*comb(k-1,l)*comb(N+k-l-1,k)*mp.exp(-t*k*(N+k-1-2*l)/(2*N)) for l in range(min(k,N))])/N)
def clag(t,k):return exp(-k*t/2)*eval_genlaguerre(k-1,1,k*t)/k if k else 1.
nodes,weights=roots_legendre(132)
for t in [.07,.35,.72,1.0]:
    # The change of variable s=s_edge sin(v) regularizes both square root support edges.
    se=2*np.arcsin(sqrt(t)/2); v=pi/2*nodes; s=se*np.sin(v)
    vals=[theta(x,t,0,np.array([0]),np.array([1.])) for x in s]
    th,bs,dths=np.array(vals).T[:3]
    dmass=(pi/2)*weights*se*np.cos(v)*(2*bs/t)*dths/(2*pi)
    for k in range(10):
        z=np.dot(dmass,np.exp(1j*k*th))
        maxerr('free_edge_quadrature_Laguerre',abs(z-clag(t,k)))
        check('finite_atomic_free_density_vs_Laguerre_moments',abs(z-clag(t,k))<5e-10)
    for N in [5,11,21,41]:
        check('true_finite_heat_Casimir_first',abs(hook(N,t,1)-exp(-t/2))<4e-15)
        check('true_finite_heat_Casimir_second',abs(hook(N,t,2)-exp(-t)*(np.cosh(t/N)-N*np.sinh(t/N)))<4e-15)
        # Comparison made for finite moments and these named arrays, not a purported uniform rate.
        for k in range(2,9):
            old=abs(hook(N,t,k)-clag(t,k)); new=abs(hook(2*N+1,t,k)-clag(t,k))
            check('fourier_finite_to_free_repeated_start_comparison',new<=old*.38+3e-13)
            maxerr('finite_repeated_start_moment_error_N41',old if N==41 else 0)
    # True finite one-point positive heat density on the circle, not the free smoothing.
    N=15; kmax=380
    cc=np.array([hook(N,t,k) for k in range(1,kmax+1)])
    x=np.arange(1024)*2*pi/1024; d=1+2*np.cos(np.outer(x,np.arange(1,kmax+1)))@cc
    check('genuine_finite_heat_density_normalization',abs(np.mean(d)-1)<1e-12)
    check('genuine_finite_heat_density_nonnegative',min(d)>-1e-11)
    check('confined_input_uniform_density_is_false',max(d)>1.5 and np.mean(d[x>2.8][x[x>2.8]<3.4])<.1)
rng=np.random.default_rng(20261230)
arrays=[([-.8,-.25,.84],[.03,.86,.11]),([-.001,.001,2.1,2.8],[.37,.31,.25,.07]),([-.5,.05,2.9],[.16,.41,.43]),([0.,.31,.87,2.8,-1.7],[.06,.08,.23,.49,.14])]
for at,p in arrays:
    at,p=np.array(at),np.array(p)
    for t in [.05,.4,1]:
        for h in [0,.03*t,.55*t]:
            x=np.linspace(-pi+0.0011,pi+0.0011,217)
            G=[theta(z,t,h,at,p) for z in x]
            ends=[i for i in range(len(G)) if 5e-4<G[i][1]<5]
            check('positive_boundary_lift_monotone_degree_one',min(np.diff([q[0] for q in G]))>0 and abs(G[-1][0]-G[0][0]-2*pi)<2e-12)
            for i in ends[::5]:
                z=x[i]; th,b,der,D,B=G[i]; eps=1e-5
                dapprox=(theta(z+eps,t,h,at,p)[0]-theta(z-eps,t,h,at,p)[0])/(2*eps)
                maxerr('inverse_boundary_slope_error',dapprox-der)
                check('true_boundary_slope_and_upper_Lipschitz',0<der<=2+1e-12 and abs(dapprox-der)<1.9e-4)
                check('strict_circular_derivative_disk',B*B+(1-D)**2<min(1.0,((b-h)/np.sinh(b))**2+1e-11))
        # every periodic boundary winding, incl intervening vacuum and seams
        c=float(at[np.argmax(p)]+.0137); ph,b,*_=theta(c,t,0,at,p)
        A=realact(c,b,ph,t,at,p)
        for v in [-7.3,-4.16,-1.74,-.62,.38,1.1,2.99,2*pi+.19]:
            xx=c+v; xxth,bb,*_=theta(xx,t,0,at,p)
            diff=realact(xx,bb,ph,t,at,p)-A
            iv=quad(lambda u:(theta(u,t,0,at,p)[0]-ph)/t,c,xx,epsabs=4e-7,epsrel=8e-8,limit=250)[0]
            maxerr('true_boundary_Bregman_integrated_geometry',iv-diff)
            check('global_Bregman_with_seams_real_holes_and_windings',diff>=-1e-12 and abs(iv-diff)<1.3e-5*(1+abs(diff)))
            ell=.09
            check('clipping_action_loss_never_exceeds_lsq_over_2',realact(xx,max(bb,ell*t),ph,t,at,p)>=A+diff-ell**2*t/2-1e-12)
            b1,b2=sorted([max(bb,ell*t),b]); endpoint=min(realact(xx,b1,ph,t,at,p),realact(xx,b2,ph,t,at,p))
            for cc in [.15,.34,.58,.79]:
                check('connectors_minimize_at_endpoint_including_wraps',realact(xx,b1*(1-cc)+b2*cc,ph,t,at,p)>=endpoint-6e-13)
        for eps in [-1e-4,2e-4]:
            # fully gauge-correct principal residue exponential, including large origin drift
            dq=(theta(c+eps,t,0,at,p)[0]-ph)
            c2=c+eps;b2=bh(c2,t,0,at,p);A2=realact(c2,b2,ph+dq,t,at,p)
            e=(A2-A)+dq*(c-ph-dq/2)/t
            check('principal_residue_gauge_leaves_quadratic_not_linear',abs(e)<5*dq*dq/t)
# Independent direct scalar-drift vs difference of the two vector drifts at assorted wraps.
for N in [3,5,9,13]:
    for k in [2,3,5,7]:
        M0=k*N
        for trial in range(8):
            x=np.sort(rng.uniform(0,2*pi,N)); z=np.sort(rng.uniform(0,2*pi,M0)); z+=rng.integers(-2,3)*2*pi
            y=np.repeat(x,k); dx=x[:,None]-x[None,:];dz=z[:,None]-z[None,:]
            np.fill_diagonal(dx,1.);np.fill_diagonal(dz,1.)
            hx=1/np.tan(dx/2);hz=1/np.tan(dz/2)
            np.fill_diagonal(hx,0.);np.fill_diagonal(hz,0.)
            fz=hz.sum(1)/(2*M0);fy=np.repeat(hx.sum(1)/(2*N),k)
            v=2*np.dot(z-y,fz-fy)/M0
            dg=z-y; different=np.arange(M0)[:,None]//k!=np.arange(M0)[None,:]//k
            hyp=hz-np.repeat(np.repeat(hx,k,axis=0),k,axis=1)
            sym=(dg[:,None]-dg[None,:])*hyp/(2*M0*M0)
            maxerr('ordered_replication_symmetrization_error',abs(v-np.sum(sym)))
            check('replicated_true_Dyson_drift_itself',abs(v-np.sum(sym))<1e-8 and v<=(k-1)/M0+1e-12)
            check('replicated_between_group_every_pair_monotone',np.max(sym[different])<=1e-12)
            check('replicated_within_packet_even_after_alcove_rotation',sym[~different].sum()<=(k-1)/M0+1e-12)
print(json.dumps({'counts':dict(sorted(C.items())),'total':sum(C.values()),'diagnostics':M,'scope':'Independent exact compact-group heat moments and genuinely disconnected circular contour geometry, not proof by finite sampling.'},indent=2,sort_keys=True))
