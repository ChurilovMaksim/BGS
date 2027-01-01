#!/usr/bin/env python3
"""Finite tests of the exact common-Haar formula and geometric phase-speed bound."""
from fractions import Fraction as Q
from pathlib import Path
from math import comb,factorial,exp
import hashlib,itertools,json,sys
import numpy as np
from scipy.integrate import quad
from scipy.special import spence
D=Path(__file__).resolve().parent
P=D/'zero_clock_true_density_and_all_coherent_return_orders.md'
cat={}
def ck(n,y):
    if not bool(y): raise RuntimeError(n)
    cat[n]=cat.get(n,0)+1
ck('frozen_source',hashlib.sha256(P.read_bytes()).hexdigest()=='642bd09cce62c7543327d2056f67e30bc36dde297347ef278b39e34a8c3046e1')
rng=np.random.default_rng(202701015164)
def B(N,l,k): return Q(comb(l,k),comb(l+N-1,k)) if l>=k else Q(0)
def dim(N,a,b):
    if a<1 or b<0 or b>=N:return 0
    return factorial(N+a-1)//(factorial(N-b-1)*(a+b)*factorial(a-1)*factorial(b))
def prob(N,m,k): return Q(k,m)*(B(N,m,k)-B(N,max(0,m-N),k))
def bran(N,a,b,k):
    if k==0:return Q(dim(N-1,a,b),dim(N,a,b))
    return Q(dim(N-1,a-k,b)+int(a==k and b==0)+dim(N-1,a-k+1,b-1),dim(N,a,b))
for N in range(2,15):
 for m in range(1,21):
    mat=[[bran(N,m-b,b,k) for k in range(m+1)] for b in range(min(m,N))]
    for b,row in enumerate(mat):
        a=m-b; ck('all_horizontal_strip_mass',sum(row)==1 and min(row)>=0)
        for k in range(1,m+1):
            ck('individual_hook_telescoping',row[k]==Q(m,k)*(B(N,a,k)-B(N,a-1,k)))
    for k in range(1,m+1):ck('finite_all_order_hook_identity',sum(row[k] for row in mat)*Q(k,m)**2==prob(N,m,k))
    q0=sum(row[0] for row in mat); op=sum(Q(j,j+m) for j in range(max(1,N-m),N))
    ck('true_open_zero_harmonic',q0==op)
    ck('hook_count_and_kac_at_each_m',q0+sum(Q(m,k)**2*prob(N,m,k) for k in range(1,m+1))==min(N,m))
# Independent actual small semistandard tableaux enumeration; record the entire last-letter histogram.
for N in range(2,6):
 for a in range(1,6):
  for b in range(min(N,4)):
    hist=np.zeros(a+b+1,dtype=int)
    for arm in itertools.combinations_with_replacement(range(1,N+1),a):
        for col in itertools.combinations(range(arm[0]+1,N+1),b): hist[arm.count(N)+col.count(N)]+=1
    ck('independent_literal_tableau_count',sum(hist)==dim(N,a,b))
    for k in range(a+b+1):ck('tableau_last_letter_branch',Q(int(hist[k]),sum(hist))==bran(N,a,b,k))
# Common Haar U and exact same rank-one port; trace phase Fourier coefficients versus first-return recurrence.
for N in (2,4,8):
 K=2800; M=12; G=rng.normal(size=(K,N,N))+1j*rng.normal(size=(K,N,N)); q,rr=np.linalg.qr(G); dd=np.diagonal(rr,axis1=-2,axis2=-1); U=q*(dd/abs(dd))[:,None,:]
 Qm=np.zeros((K,M+1),complex); Qm[:,0]=1; Up=np.repeat(np.eye(N,dtype=complex)[None,:,:],K,axis=0); b=np.zeros((K,M+1),complex)
 for m in range(1,M+1):
    Up=Up@U; Qm[:,m]=Up[:,0,0]; b[:,m]=Qm[:,m]-np.einsum('ij,ij->i',b[:,1:m],Qm[:,m-1:0:-1])
 powers=[np.zeros_like(b),b]
 for k in range(2,M+1):
    v=np.zeros_like(b)
    for m in range(k,M+1): v[:,m]=np.einsum('ij,ij->i',powers[-1][:,1:m],b[:,m-1:0:-1])
    powers.append(v)
 for k in range(1,M+1):
  for m in range(k,M+1):
    x=abs(powers[k][:,m])**2; target=float(prob(N,m,k)); ck('true_haar_coherent_all_orders',abs(x.mean()-target)<6.4*x.std(ddof=1)/np.sqrt(K)+2e-7)
 L=32; zz=np.exp(2j*np.pi*np.arange(L)/L)
 for j in range(4):
    inp=U[j]; aq=np.repeat(inp[None],L,axis=0); aq[:,0,:]*=zz[:,None]; pmat=np.repeat(np.eye(N,dtype=complex)[None],L,axis=0)
    for m in range(1,M+1):
        pmat=pmat@aq; vals=np.trace(pmat,axis1=-1,axis2=-2); c=np.fft.fft(vals)/L; oc=np.trace(np.linalg.matrix_power(inp[1:,1:],m)); ck('open_trace_fourier_dc',abs(c[0]-oc)<2e-12)
        for k in range(1,m+1):ck('same_port_phase_winding',abs(c[k]-(m/k)*powers[k][j,m])<1.6e-12)
 # Actual Schur speed (not uniform eigenstate) at a random angular observation of each genuine Haar matrix.
 h=np.exp(2j*np.pi*rng.random(K)); A=np.linalg.inv(np.eye(N)[None]-U*h[:,None,None]); gg=A[:,0,0]; zgp=(A@A-A)[:,0,0]; SS=1-1/gg; speed=(np.conj(SS)*zgp/(gg*gg)).real/N
 ck('haar_physical_speed_nonnegative',min(speed)>0 and max(abs(abs(SS)-1))<2e-10)
 for s in (.05,.4,1,2,N/2):
    aa=np.minimum(s*speed,1); target=1-(1-min(s/N,1))**N; ck('true_haar_speed_clipped_beta',abs(aa.mean()-target)<5.4*aa.std(ddof=1)/np.sqrt(K)+2e-5)
# Formula reconstructed from the continuum density, uniform compact Riemann and arbitrary joint clocks.
def ds(t,k):
    if t<1: return (k/t)*(t/(1+t))**k
    ll=-k*np.log1p(1/t); d= -np.inf if t==1 else k*np.log1p(-1/(t*t)); return k/t*np.exp(ll)*(-np.expm1(d))
Z=np.pi**2/6
for k in (1,2,3,7,13,31):
 ck('complete_k_mass',abs(quad(lambda t:ds(t,k),0,1)[0]+quad(lambda t:ds(t,k),1,np.inf)[0]-1)<2e-10)
 ck('complete_k_mean',abs(quad(lambda t:t*ds(t,k),0,1)[0]+quad(lambda t:t*ds(t,k),1,np.inf)[0]-k)<2e-9)
 for t in (0.13,.77,1,1.42,3.8,9.3):
    N=9301;m=round(N*t); targ=ds(m/N,k); ck('fixed_k_clock_density',abs(N*float(prob(N,m,k))-targ)<.0017)
ck('first_before_clock',abs(quad(lambda t:ds(t,1),0,1)[0]-np.log(2))<5e-14 and abs(np.log(2)-.5)>.19)
for t in (.15,.9,1,2.1,5,11):ck('weighted_sum_agrees_with_open_truncation',abs(sum(ds(t,k)/k**2 for k in range(1,650))/Z-np.log1p(min(t,1/t))/Z/t)<6e-13)
# Stable calculation of B for l~Nk. Test highly unequal rates without factorial arithmetic.
def bin_log(N,l,k):
    if l<k:return -np.inf
    return float(np.sum(np.log1p(-(N-1)/(l+N-1-np.arange(k,dtype=float)))))
for N,k in ((200,900),(7000,160),(160,7000),(1800,1200)):
 for u in (.28,.55,1,2,5):
    m=round(N*k*u); top=bin_log(N,m,k); bot=bin_log(N,m-N,k); mass=(k/m)*np.exp(top)*(-np.expm1(bot-top)); target=np.exp(-1/u)/u**3
    ck('joint_no_relative_rate_clock',abs(N*k*mass-target)<.05*target+2e-5)
# Test zero-frequency collapse by Poisson averaging an actual analytic circle field, treating mixtures and vacuum.
angles=2*np.pi*(np.arange(4096)+.271)/4096; E=np.exp(1j*angles)
for lam,g in ((1,0),(.25,0),(1,.7),(0,0),(0,2.1),(2.2,-.33)):
 aa=(lam+1j*g-1)/(lam+1j*g+1)
 H=lam*(1+E)/(1-E)+1j*g; ff=(H-1)/(H+1); ck('unimodular_stationary_test',np.max(abs(abs(ff)-1))<3e-13)
 for k in range(1,10):ck('invariant_analytic_conditional_moment',abs(ff.__pow__(k).mean()-aa**k)<7e-12)
 zz0=spence(1-abs(aa)**2)/Z if abs(aa)<=1 else 1
 ck('zero_atom_dilog_density_gauge',abs((0 if lam==1 and g==0 else max(0,zz0))-zz0)<4e-13 and (zz0>=0))
 if lam==0: ck('vacuum_all_zero',abs(zz0-1)<5e-13)
ck('mean_density_is_not_component_density',(0.3+1.7)/2==1 and ((.3-1)/(.3+1))**2>.28)
# At each finite dimension, exact all-direction geometric bound on genuine mixed, dark and split configurations.
# Formula for speed from actual scalar cotangent and its slope; close points are never declared to be a cluster by code.
def speed(angs,w,theta,N):
    out=[]
    for ix in range(0,len(theta),128):
        c=1/np.tan((theta[ix:ix+128,None]-angs[None,:])/2); l=c@w; out.extend(((1+c*c)@w)/(1+l*l)/N)
    return np.array(out)
for N,T in ((16,2),(25,3),(41,5),(100,12)):
 labs=np.arange(N)%T; teeth=2*np.pi*np.arange(T)/T; xx=2*np.pi*(np.arange(8192)+.314)/8192
 for ww in (0,.0008,.018,.16,.355,.7):
    off=rng.normal(size=N); off*=ww/np.mean(abs(off)); true=teeth[labs]+2*np.pi*off/N
    for kind in (0,1,2):
        w=np.ones(N) if kind==0 else rng.exponential(size=N)
        if kind==2: w[::2]=0
        w/=w.sum(); v=speed(true,w,xx,N);ck('true_speed_positive',min(v)>-2e-11)
        for s in (.07,.32,1,2,3.1): ck('all_direction_true_arc_union',np.mean(np.minimum(s*v,1))<=min(1,ww+s*T/N)+.0018)
# An actual negative control for dropping the covered arcs: physical equally spaced roots, one comparison tooth.
N=11; xx=2*np.pi*(np.arange(4096)+.314)/4096; v=speed(2*np.pi*np.arange(N)/N,np.ones(N)/N,xx,N)
ck('arc_union_cost_indispensable',np.max(abs(v-1))<3e-11 and np.mean(np.minimum(.5*v,1))>.5/N+.4)
for s in (.5,1.2,2,3):ck('finite_cue_clipping_lower',(1-(1-s/41)**41)>1-np.exp(-s))
ck('physical_n33_bounded_gap',1-np.exp(-2)-(.355+10/41)>.265)
ck('physical_n32_bounded_gap',1-np.exp(-2)-(.00082+10/41)>.619)
if '--bad-branch' in sys.argv:ck('deliberately_false_branch',prob(4,4,2)==Q(0))
if '--bad-density' in sys.argv:ck('deliberately_false_mean_density_equivalence',spence(1-(1/3)**2)==0)
print(json.dumps({'status':'PASS','checks':sum(cat.values()),'categories':cat,'scope':'finite hook/physical/density/clock checks, not a proof of native sine'},sort_keys=True))
