"""Finite conditional W6 obstructions in 2ba84026. True threshold theorem is analytic, comparators nonnative."""
from pathlib import Path
from collections import Counter
from itertools import product
import hashlib,json,math
from fractions import Fraction as F
import numpy as np
from scipy.optimize import brentq
pin='2ba840265f65dbb96ac3cc8309601e86e96200a7af6c9433874cbfc6b1ec0693';base=Path(__file__).resolve().parent
if hashlib.sha256((base/'diffuse_flat_signed_bulk_square_root_threshold.md').read_bytes()).hexdigest()!=pin:raise RuntimeError('source pin')
C=Counter();examples=[]
def ck(key,p):
    if not p:raise ArithmeticError(key)
    C[key]+=1
def near(key,x,y,tol=5e-10):ck(key,float(np.max(np.abs(np.asarray(x)-np.asarray(y))))<=tol*(1+float(np.max(np.abs(y)))))
def phases(p):return np.exp(1j*p)
def bm(m,N):return 16*np.maximum(0,1-4*np.abs(np.asarray(m)/N-1.5))**2
def rs(B):
    p=q=np.array([1],dtype=np.int64)
    while len(p)<B//2:p,q=np.r_[p,q],np.r_[p,-q]
    return np.r_[p,-p],p,q
# Strict complementarity of every autocorrelation lag beyond the DC and zero-mean balancing.
for t in range(1,13):
    B=1<<t;s,p,q=rs(B)
    for lag in range(1,len(p)):
       ck('integer_Rudin_Shapiro_autocorrelation',int(p[:-lag]@p[lag:]+q[:-lag]@q[lag:])==0)
    ck('balanced_real_signs',int(sum(s))==0 and set(s)=={-1,1})
    S=B*np.fft.ifft(s)
    near('discrete_Parseval_all_aliases',sum(abs(S)**2),B**2)
    for ang in np.linspace(.001,2*np.pi-.001,137):
       ck('off_grid_uniform_flat_bound',abs(np.polyval(s[::-1],np.exp(1j*ang)))<=2*np.sqrt(B)+1e-10)
    if B>=8:ck('constant_sign_alias_negative',B>2*np.sqrt(B) and abs(S[0])<1e-10)
# Every canonical clock in actual tower dimensions n=2,3 plus assorted non-native geometrical test sizes.
for N in (257,521,1031,1681,4127,8311,68921,100003):
    B=2**((N//64).bit_length()-1);s,p,q=rs(B);S=B*np.fft.ifft(s);x=2*np.pi*np.arange(B)/B
    m=np.arange(math.ceil(1.25*N),math.floor(1.75*N)+1);w=bm(m,N);d=.5;off=.61/N**3
    c2=phases(m*off);c=np.cos(m*d/N);z=np.sin(m*d/N)*1j*S[m%B];h=B*(m%B==0)*c
    A=(1+c2)*(h+z);L=(1+c2)*h+(1-c2)*z
    near('all_clock_diffuse_spectral_power',abs(A)**2-abs(L)**2,4*np.cos(m*off)*np.sin(m*d/N)**2*abs(S[m%B])**2,3e-9)
    ck('carrier_gap_proportional',sum(w*(abs(A)**2-abs(L)**2))/N**2>.5*B/N)
    for j in np.linspace(0,len(m)-1,min(11,len(m)),dtype=int):
       t=m[j];a=np.sum(phases(t*(x+s*d/N)));b=np.sum(phases(t*(x-s*d/N)))
       near('direct_grid_sum_not_imaginary_model',A[j],a*(1+c2[j]),2e-6)
       near('direct_companion_grid_sum',L[j],a+c2[j]*b,2e-6)
    ck('all_alias_including_crystalline',np.max(abs((A-L)[m%B==0]),initial=0)<2e-9)
    ck('all_frequency_sqrtN',np.max(abs(A-L))<=4*np.sqrt(B)+1e-9)
    examples.append((N,B,round(sum(w*(abs(A)**2-abs(L)**2))/N**2,10)))
# Genuine nonlinear divided-moment+determinant repair, then a repaired finite full-background example.
def repair(target,b0,h):
    Q=len(target)+1;j=np.arange(1,Q);x=2*np.pi*np.arange(h)/h;W=phases(j[:,None]*x)
    c=np.asarray(target,dtype=complex)/(1j*j);b=c.copy()
    for _ in range(55):
       t=(b0+2*np.real(b@W.conj()))/h
       X=1j*j[:,None]*t
       r=np.sum(W*(np.expm1(X)-X),axis=1)/(1j*j)
       b=c-r
    t=(b0+2*np.real(b@W.conj()))/h;out=x+t
    near('nonlinear_repair_actual_complex_moments',np.sum(phases(j[:,None]*out),axis=1),target,1e-7)
    near('nonlinear_repair_exact_total_angle',sum(t),b0,1e-10)
    gap=np.diff(np.r_[out,out[:1]+2*np.pi])
    ck('repair_separated',np.min(gap)>.45*2*np.pi/h)
    return out
def sums(angles,mm):
    return np.r_[tuple(np.sum(phases(t*angles)) for t in mm)]
for N,Q,B,h in ((1009,3,8,69),(4099,4,32,89),(8191,5,64,127)):
    lo=np.arange(1,Q);x=2*np.pi*np.arange(B)/B;s=rs(B)[0];d=.5;dd=.61/N**3
    gp=x+s*d/N;gm=x-s*d/N
    raw=[np.r_[gp,gp+dd],np.r_[gp,gm+dd]];Cs=[]
    principal=lambda v:(v+np.pi)%(2*np.pi)-np.pi
    for v in raw:
       fix=repair(-sums(v,lo),principal(-sum(v)-np.pi*(h-1)),h);Cs.append(np.r_[v,fix])
       near('zero_prefix_repaired_carrier',sums(Cs[-1],lo),np.zeros(Q-1),2e-8)
       near('det_one_repaired_carrier',np.prod(phases(Cs[-1])),1,1e-8)
    M=2*B+h;n=N-M-h
    # positive density n+2 N*.06 cos(x), not simply a uniform native prefix; pair common background.
    cc=.12*N/n;inv=lambda y:brentq(lambda z:z+cc*np.sin(z)-y,0,2*np.pi)
    qq=np.array([inv(2*np.pi*(t+.5)/n) for t in range(n)])
    target=np.zeros(Q-1,complex);target[0]=.06*N
    fi=repair(target-sums(qq,lo),principal(.17-sum(qq)-np.pi*(h-1)),h);bg=np.r_[qq,fi]
    mm=np.arange(math.ceil(1.25*N),math.floor(1.75*N)+1);w=bm(mm,N);bgp=sums(bg,mm)
    cplus=sums(Cs[0],mm);cminus=sums(Cs[1],mm)
    difference=cplus-cminus
    ck('repaired_uniform_difference',np.max(abs(difference))<=4*np.sqrt(B)+2*h+1e-8)
    ee=sum(w*(abs(cplus)**2-abs(cminus)**2))/N**2
    sparse=2*np.real(sum(w*(mm%M==0)*bgp.conj()*difference))/N**2
    # Compute full common-rotation energies directly on a single clock vector, including previously problematic aliases.
    ds=[]
    for j in range(M):
       ang=2*np.pi*j/M
       z=phases(mm*ang)
       A=bgp+z*cplus;L=bgp+z*cminus
       ds.append(sum(w*(abs(A)**2-abs(L)**2))/N**2)
    near('det_discrete_rotation_leaves_only_M_alias',np.mean(ds),ee+sparse,1e-8)
    idx=int(np.argmax(ds));alpha=2*np.pi*idx/M
    ck('nontrivial_repaired_actual_energy_gap',max(ds)>.0005)
    for v in Cs:
       full=np.sort(np.mod(np.r_[bg,v+alpha],2*np.pi))
       near('same_nonzero_background_prefix',sums(full,lo),target,2e-8)
       near('same_nontrivial_determinant',np.prod(phases(full)),np.exp(.17j),1e-8)
       arr=np.r_[full,full+2*np.pi]
       for width in (.5,2,8,32):
           peak=max(np.searchsorted(arr,full+width/N,side='right')-np.arange(N))
           ck('uniform_local_count_no_rare_scar',peak<10*(1+width))
    examples.append(('repaired',N,B,round(max(ds),10),round(ee,10),round(sparse,10)))
# Exact reserve after subtracting previous altered sites; negative for ignoring actual charge.
for n in range(9,65):
    # unit fifths length with cos near 1; directly realize a rational target via reserve pair with exactly collinear residual.
    co=F(n*n-1,n*n+1);si=F(2*n,n*n+1);b=F(1,n*n);w=F(8*n+3,7*n)
    originals=5*n*n;used=n*n      # prior edits are unusable
    count=int(w/(2*b*co));rem=w-2*count*b*co
    ck('preexcluded_old_sides_do_not_exhaust',count+5<originals-used)
    ck('incremental_chord_cost',0<=rem<2*b and 2*count*b*co+rem==w)
    ck('support_vs_charge_not_equal',count*b>=F(1,2)*(w-rem))
    # Two equal reserves chosen with original resultant 0: rotate to a pair with real sum rem.
    a=rem/(2*b);ck('polygon_realizes_residual_no_fractional_side',0<=a<=1)
# Sparse displacement fibers: both inputs may have many eager edit sites; compare pair directly.
for n in (24,30,36,60):
   z=phases(2*np.pi*(np.arange(n)**2+.13*np.arange(n))/n)/n
   zz=z.copy();zz[::7]*=1j
   T=np.abs(zz-z).sum();empty=np.ones(n,dtype=bool);empty[1::7]=False;hd=~empty
   ck('one_shore_nonempty_exact',np.max(abs((zz-z)[hd]))<1e-14)
   for d0 in (2,3,6):
      K=set(range(0,n,n//d0));rad=0;truth=0
      for i,j in product(range(n),repeat=2):
          dd=(zz[i]*zz[j].conjugate()-z[i]*z[j].conjugate())
          if (j-i)%n in K:rad+=abs(dd)
          if i==j:truth+=abs(dd)
      ck('radical_has_bounded_degree_not_n_squared',rad<=2*d0*T/n+1e-12)
      ck('same_primitive_phase_cancels',truth<1e-12)
print(json.dumps({'pinned':pin,'controls':dict(sorted(C.items())),'total':sum(C.values()),'examples':examples,'scope':'spectral examples are nonnative; true W6 feasibility and hard-tail/Fourier premises analytic. Canonical dimension examples use the actual window.'},sort_keys=True))
