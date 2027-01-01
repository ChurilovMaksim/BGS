"""Independent finite tests for f50c9c77. Synthetic spectra; not verification of a native asymptotic."""
from collections import Counter
from fractions import Fraction as Fr
from itertools import combinations, product
import json, math, sys
import numpy as np
Q4=(1,1j,-1,-1j)
cnt=Counter()
def ck(key,statement):
    if not statement: raise ArithmeticError(key)
    cnt[key]+=1
def n2(z): return int(z.real)**2+int(z.imag)**2
def q4(z): return Q4[z%4]
# Fejer and donor sampling entirely discrete, without replacement; tests exact.
for weights in product(range(4), repeat=4):
    if not sum(weights): continue
    a=[sum(w*q4(t*j) for t,w in enumerate(weights)) for j in range(4)]
    for q in range(2,10):
        H=lambda b: sum((q-abs(j))*n2(a[(b+j)%4]) for j in range(1-q,q))
        for b in range(4): ck('exact_fejer_positive',0<=H(b)<=H(0))
for q in (2,6,10):
    v=[1-q4(j) for j in range(4)]
    H=lambda b: sum((q-abs(j))*n2(v[(b+j)%4]) for j in range(1-q,q))
    ck('no_signed_fejer',H(2)>H(0))
for N in range(5,10):
    data=[q4(i*i+i//2) for i in range(N)]
    for k in range(1,N+1):
        for j in range(1,8):
            p=sum(x**j for x in data)
            vs=[n2(N*sum(x**j for x in s)-k*p) for s in combinations(data,k)]
            ck('exact_donor_variance',Fr(sum(vs),len(vs)*N*N*k*k)==Fr((N-k)*(N*N-n2(p)),k*(N-1)*N*N))
# Integer exponents for rotated combs, including determinant sign for individual even-sided polygons.
for d in range(2,18):
    b=37
    for s in (1,9,23):
        ang=[s+z*b for z in range(d)]+[-s+z*b for z in range(d)]
        ck('exact_paired_determinant',sum(ang)%(b*d)==0)
        if d%2==0: ck('even_polygon_sign',sum(z*b for z in range(d))%(b*d)==b*d//2)
        for j in range(1,d):
            ck('exact_cyclic_cancellation',len({(j*z)%d for z in range(d)})>1 and len({(j*z)%d for z in range(d)})*math.gcd(d,j)==d)
# Integer character integration vs direct two-ensemble enumeration (m-realized offsets are varied).
# Explicit background updated pointwise, including non-real background; cross terms must disappear.
for d in (2,5,8):
    for phase in ((1,1),(1,1,1),(1,-1j,-1),(1j,-1j,1,1)):
        L=len(phase)
        for C in (0,-2+3j,71-203j):
            meas=lambda u:n2(C+2*d*sum((z*r).real for z,r in zip(phase,u)))
            locked=Fr(sum(meas((r,)*L) for r in Q4),4)
            unlocked=Fr(sum(meas(rr) for rr in product(Q4,repeat=L)),4**L)
            target=2*d*d*(n2(sum(phase))-L)
            ck('exact_locked_gap_all_backgrounds',locked-unlocked==target)
            if L>1 and len(set(phase))==1: ck('cannot_drop_opposite_partner',target!=target//2)
            if len(set(phase))>1: ck('noncoherent_offsets_adverse',target<=0)
def geom(x): return np.exp(1j*x)
def sums(a,jj): return np.asarray([geom(j*a).sum() for j in jj])
# MONOTONE synthetic native spectrum with nonzero transition traces, arbitrary donor, strictly nonzero determinant correction.
rng=np.random.default_rng(75541)
tau=2*math.pi
def cubature(N,k,q,Q):
    jj=np.arange(1,Q)
    theta=tau*(np.arange(N)+.1831*(q%3+1))/N
    angles=theta+.09*np.sin(theta+.079*q)+.018*np.sin(q*theta-.193)
    p=sums(angles,jj)
    ck('nontrivial_transition_trace',abs(p[q-1])/N>.007)
    for it in range(300):
        S=rng.choice(N,k,replace=False)
        r=sums(angles[S],jj); e=r/k-p/N
        if sum(abs(e)**2)<=Q/k: break
    else: raise ArithmeticError('balanced_donor_exists')
    mask=jj>=q
    u=r.copy(); u[mask]-=(k/N)*p[mask]
    ck('positive_padded_native',2*sum(abs(p[~mask]))/N<.6)
    ck('positive_donor_density',2*sum(abs(u))/k<.63)
    h=23*Q**2; D=Q; L=k//(36*D); B=2*L*D; M=k-B-h
    ck('positive_quantile_density',M>2*sum(abs(u)))
    def cdf(x):
        integ=sum((a*(1-np.exp(-1j*j*x))/(1j*j)).real for a,j in zip(u,jj))
        return (M*x+2*integ)/tau
    z=np.arange(M)
    sample=z+.5+.31*np.cos(2*tau*(z+.28)/M)+.042*np.sin(z*1.173)
    lo=np.zeros(M); hi=np.full(M,tau)
    for it in range(53):
        x=(lo+hi)/2
        side=cdf(x)<sample
        lo=np.where(side,x,lo); hi=np.where(side,hi,x)
    yy=(lo+hi)/2
    ck('one_in_each_quantile_interior',np.all(abs(cdf(yy)-sample)<5e-8) and np.all(np.diff(yy)>0))
    ytr=sums(yy,jj)
    c=(u-ytr)/(1j*jj)
    ck('quadrature_variation',.03<max(abs(c))<=tau+1e-8)
    base=tau*np.arange(h)/h
    b0=((sum(angles[S])-sum(yy)-sum(base)+math.pi)%tau)-math.pi
    ck('nonzero_det_correction',abs(b0)>.001)
    E=np.exp(1j*np.outer(jj,base))
    def shifts(b):
        return (b0+2*np.real(np.sum(b[:,None]*E.conj(),axis=0)))/h
    def rem(b):
        z=jj[:,None]*shifts(b)
        return np.sum(E*(np.expm1(1j*z)-1j*z),axis=1)/(1j*jj)
    b=np.zeros(Q-1,dtype=complex)
    ck('nonzero_nonlinear_correction',max(abs(rem(c)))>4e-7)
    for it in range(16):
        nb=c-rem(b)
        if max(abs(nb-b))<1e-14: b=nb;break
        b=nb
    ck('fixed_point_residual',max(abs(b+rem(b)-c))<1e-11)
    dt=shifts(b); corr=base+dt
    ck('dft_det_exact_scale',abs(sum(dt)-b0)<4e-11 and max(abs(E@dt-b))<2e-10)
    ck('nonlinear_moments',max(abs(sums(corr,jj)+ytr-u))<1e-8)
    ck('ordered_correctors',min(np.diff(np.r_[corr,corr[0]+tau]))>math.pi/h)
    ck('native_product',abs(geom(sum(angles[S])-sum(yy)-sum(corr))-1)<3e-8)
    ck('transition_not_native',max(abs(u[mask]-r[mask]))>.006*k)
    J=1j*jj[:,None]*np.exp(1j*np.outer(jj,corr))
    jac=np.vstack((np.ones(h),J.real,J.imag))
    for ix in range(0,h,1+h//53):
        ev=np.linalg.eigvalsh(jac@jac.T-np.outer(jac[:,ix],jac[:,ix]))
        ck('deleted_column_submersion',ev[0]>.05*h)
    retained=np.delete(angles,S)
    pos=np.around((np.r_[retained,yy,corr]%(tau))/tau,13)
    ck('distinct_native_and_repair',len(np.unique(pos))==len(pos))
    # Strong form: reject common wrong targets, including omitting i*j from the Jacobian.
    ck('wrong_linear_placement_rejected',max(abs(sums(base+shifts(c),jj)+ytr-u))>1e-7)
    ck('wrong_determinant_branch_rejected',abs(geom(sum(angles[S])-sum(yy)-sum(base))-1)>.0005)
for q in (3,4,5,6,7):
    Q=q+1+(q%2); h=23*Q*Q; k=10*h+7;N=5*k+17
    cubature(N,k,q,Q)
# Independent direct evaluation of canonical weighted progression; verify sharp gap normalized to finite L(L-1).
for N in (251,478,817,1007,2293,4309):
    for d in (3,7,11,16):
        m=np.arange((5*N+3)//4,7*N//4+1)
        w=16*np.maximum(0,1-4*np.abs(m/N-1.5))**2
        on=(m%d)==0
        ck('progression_riemann',abs(sum(w[on])*d/N-8/3)<32*d/N)
        for L in (3,5,12):
            off=np.arange(1,L+1)/((L+1)*N**3)
            coh=np.abs(np.sum(np.exp(1j*np.outer(m[on],off)),axis=1))**2-L
            diff=np.dot(w[on],2*d*d*coh)/N**2
            sharp=(16/3)*d*L*(L-1)/N
            ck('sharp_weighted_gap',.95<diff/sharp<1.07)
            A=.83
            eventwidth=tau*A/N-(off[-1]-off[0])
            ck('disjoint_rare_teeth',0<eventwidth<tau/d and d*eventwidth/tau*L**2>.99*A*d*L**2/N)
# Earlier, fixed native repeats below 2q, not at/above it; sharp sign of margin estimate.
for q in range(5,71):
    for d in range(q,2*q):
        ck('all_transition_divisors_native',all(e<q for e in range(1,d) if d%e==0))
    ck('double_clock_mutation',q in [e for e in range(1,2*q) if (2*q)%e==0])
    S=3; I=4; p=1
    ck('unsafe_shrink_without_repeat_disk',abs(p-I)==S and abs(p/2-I)>S)
print(json.dumps({'scope':'finite peer replay, synthetic spectra; no native Sine2 or full theorem certification','controls':dict(sorted(cnt.items())),'total':sum(cnt.values())},sort_keys=True))
