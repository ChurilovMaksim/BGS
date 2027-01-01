"""Independent finite counterparts, ce202+aadded. No asymptotic physical FUP or phase simulation."""
from pathlib import Path
from collections import Counter
import hashlib, json, math, itertools
import numpy as np
from sympy import mobius
from fractions import Fraction as F
root=Path(__file__).resolve().parents[2]
want={'noncommon/native_maximal_pressure_noncommon_two_shore_signed_deletion.md':'ce20224679d4024e534c9eb7fb9df26578dc0152002a80e5ea7e76c36f35fd27','wiener/compact_bare_wiener_phase_reservoir_and_optimal_sparse_retuning.md':'aadded03c59389678371044721c5447ce58c18fcc4166ca28541de8b56ae9193'}
for f,h in want.items():
    if hashlib.sha256((root/'neumann_20270101/native_noncommon'/f).read_bytes()).hexdigest()!=h:raise RuntimeError('source pin '+f)
C=Counter()
def ck(key,p):
    if not p:raise ArithmeticError(key)
    C[key]+=1
# Each circular X window has a P; every tested circular Y window includes a whole run, incl long seam.
def blocks(m,b):
    v=[b]*(m//b); v[-1]+=m%b; a=0
    for z in v: yield a,z;a+=z
for L in range(2,7):
    b=16*L**2
    for u in (3,4,7):
      for t in (0,1,b//3,b-1):
        m=u*b+t
        px={a for a,s in blocks(m,L)}
        runs={a+1 for a,s in blocks(m,b)}
        X=np.array([v in px for v in range(m)],dtype=int); R=np.array([v in runs for v in range(m)],dtype=int)
        Xcum=np.r_[0,np.cumsum(np.tile(X,3))]; Rcum=np.r_[0,np.cumsum(np.tile(R,3))]
        for i in range(m):
            ck('all_cyclic_X_hit',Xcum[i+2*L+1]-Xcum[i]>=1)
            ck('all_cyclic_Y_complete_run',Rcum[i+2*b+3]-Rcum[i]>=1)
        # Shift is arbitrary: it suffices to check every X phase against one guaranteed whole Y run.
        for j in range(m):
            ck('independent_phase_at_run',Xcum[j+3*L]-Xcum[j]>=1)
# Autocorrelations on exact finite bare groups.  Numpy FFT normalization divided by group size.
for q in (7,11,13,17,19):
    idx=np.indices((q,q)); x,y=idx; d=q*q
    mask=np.zeros((q,q));mask[0,0]=2;mask[1,0]=1;mask[0,1]=3
    g=np.fft.ifft2(np.abs(np.fft.fft2(mask))**2).real/np.sum(mask*mask)
    Aw=lambda a:np.abs(np.fft.fft2(a)/d).sum()
    ck('true_autocorr_peak_and_A',abs(g[0,0]-1)<2e-14 and abs(Aw(g)-1)<2e-13)
    # Genuine automorphism [[3,-4],[-2,3]], det 1.
    xx,yy=x.copy(),y.copy();prod=np.ones((q,q))
    for j in range(9):
        # Varied centers test norm contraction even when their supports do not meet.
        gg=g[(xx-(3**j))%q,(yy-(2*j))%q]
        ck('translate_pull_norm',abs(Aw(gg)-1)<3e-13)
        prod*=gg;ck('product_contracts',Aw(prod)<=1+5e-13)
        xx,yy=(3*xx-4*yy)%q,(-2*xx+3*yy)%q
    h=(g>.03).astype(float);ck('hard_indicator_not_free',Aw(h)>1.05)
    # Factor-preserving masks around the zero orbit keep nonzero maximum; by positivity have A=1 exactly.
    xx,yy=x.copy(),y.copy();prod=np.ones((q,q))
    for j in range(8):
        prod*=g[xx,yy];xx,yy=(3*xx-4*yy)%q,(-2*xx+3*yy)%q
        ck('nonvacuous_calendar_A',prod[0,0]>.99999999 and abs(Aw(prod)-1)<1e-12)
# Genuine Mobius masks on synthetic cyclic periodic names with nonconstant complex roots/weights.
for m in range(2,13):
    dv=[e for e in range(1,m+1) if m%e==0]; root_sums={e:0j for e in dv};pri=0j
    for bits in itertools.product((0,1),repeat=m):
        ps=[e for e in dv if bits==bits[e:]+bits[:e]]
        f=sum((i+1)*v for i,v in enumerate(bits));w=complex((f%7)-3,(f*f%9)-4)
        mob=sum(int(mobius(m//e)) for e in ps)
        ck('proper_Mobius_exact',mob==int(min(ps)==m))
        for e in ps:root_sums[e]+=w
        if min(ps)==m:pri+=w
    ck('signed_weighted_Mobius_no_floor',pri==sum(int(mobius(m//e))*root_sums[e] for e in dv))
# Independent rerooting and conjugation with a nonseparable coefficient matrix, including extended support.
Z=range(4); group=list(itertools.product(Z,Z))
def char(v,z): return (1j)**((v[0]*z[0]+v[1]*z[1])%4)
def orb(z):return [((z[0]+j*z[1])%4,z[1]) for j in Z]
xs=orb((0,1));ys=orb((0,3))
DX={z:(z[0]+1)/4 for z in xs}
DY={z:(1,4,3,2)[z[0]]/4 for z in ys}
bx=1+2j;by=3-1j
for off in Z:
    Kc={((1,0),(1,0)):(1j)**off/4,((2,0),(3,0)):(1j)**(1+off)/4,((0,0),(0,0)):.5}
    K=lambda x,y:sum(c*char(v,x)*char(w,y) for (v,w),c in Kc.items())
    raw=sum(DX[x]*DY[y]*bx*by.conjugate()*K(x,y) for x in xs for y in ys)
    px=lambda v:sum(DX[x]*bx*char(v,x) for x in xs)
    py=lambda w:sum(DY[y]*by*char(w,y) for y in ys)
    cp=sum(c*px(v)*py(tuple(-a for a in w)).conjugate() for (v,w),c in Kc.items())
    ck('joint_inverse_character_reroot',abs(raw-cp)<1e-13)
    ck('joint_norm_one_bound',abs(raw)<=max(abs(px(v)) for v in group)*max(abs(py(w)) for w in group)+1e-12)
    wrong=sum(c*px(v)*py(w).conjugate() for (v,w),c in Kc.items())
    ck('wrong_conjugate_character_detected',abs(raw-wrong)>1e-4)
    synchronous=4*sum(DX[x]*DY[y]*bx*by.conjugate()*K(x,y) for x,y in zip(xs,ys))
    ck('wrong_shared_reroot_detected',abs(synchronous-raw)>1e-4)
# Sharp support/cost coefficient: exact 3-4-5 rotations approaching the antipodal cone.
for t in range(4,105):
    co=F(t*t-1,t*t+1);si=F(2*t,t*t+1)
    ck('cone_exact_direction',co*co+si*si==1 and co>0)
    z=(-co,si);ref=(co,si)
    ck('exact_collinear_chord',ref[1]-z[1]==0 and ref[0]-z[0]==2*co)
    ck('angular_cost_second_order',F(1,2)<=1/(2*co)<=F(1,2)+F(2,t*t))
# Distinct noncommuting matrices with chronology and extracted free trace-class factor.
O=np.array([[.6,-.8],[.8,.6]]);P=np.array([[0,1],[1,0]],dtype=float);D=np.diag([.8,.05])
for runs in range(1,8):
  for ln in range(1,15):
    A=np.eye(2)
    for it in range(runs):
      for j in range(ln):A=(O if (it+j)%2 else P)@D@A
      A=np.linalg.matrix_power(O,it+1)@A
    ck('mixed_schedule_trace',abs(np.trace(P@A))<=2*(.8**(ln*runs))+2e-14)
# Two different roots of unity yield opposite first-harmonic contributions of the same (unmodified) product.
for n in (16,20,24,28,32,36):
    ph=np.exp(2j*np.pi*np.arange(n)/n);z=(ph[:,None]*ph.conj()[None,:]).ravel()
    pk=z.real>.7;ng=z.real<-.7
    ck('joint_positive_negative_angular_mass',abs(np.sum(z))<1e-11 and pk.sum()==ng.sum() and np.sum(z.real[pk])>.1*n*n and np.sum(z.real[ng])<-.1*n*n)
print(json.dumps({'pinned':want,'controls':dict(sorted(C.items())),'total':sum(C.values()),'scope':'independent synthetic algebra, calendar and gate checks; actual FUP and proper period proof audited separately'},sort_keys=True))
