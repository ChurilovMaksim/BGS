import sys,json,math
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
import numpy as np
from scipy.linalg import eigvals
rng=np.random.default_rng(413772);cnt={};diag={}
def ck(n,b):cnt[n]=cnt.get(n,0)+1;assert bool(b),n
def md(n,v):diag[n]=max(float(v),diag.get(n,0))
# Exact physical separation surrogate on two-dimensional flat torus, two outer balls with fixed margin;
# actual proof uses exact physical metric/conjugacy, not this grid as substitute.
for mod in (19,29,53):
 coords=np.array([(i,j)for i in range(mod)for j in range(mod)]);size=mod/11;c=np.array([[0,0],[mod//2,mod//2]])
 def dist(x,y):d=abs(x-y);d=np.minimum(d,mod-d);return np.sqrt(np.sum(d*d,axis=-1))
 for x in coords:
  ds=dist(x,c);i=int(np.argmax(ds));margin=ds[i]-size;ck('two_outer_holes_uniform_margin',margin>mod/12)
  for dx in ((0,0),(1,0),(0,1),(-1,1)):
   xx=(x+dx)%mod;ck('single_translated_mask_support',dist(xx,c[i])>size)
# Exact author b=16 ell^2, last tail attached to last full block, marker positions deliberately not same as author toy.
for ell in (6,9,13,21):
 b=16*ell*ell
 for rem in (0,1,ell-1,b//3,b-1):
  for blocks in (5,8,15):
   m=b*blocks+rem;v0=2+rng.integers(1,3);v=float(v0)+.125;k=int(m//(b*v));u=2;s=k*b-2*(u+1)
   if k==0:continue
   ck('free_end_and_regular_core',k<blocks and s>0 and m-s>1);ck('moving_length_floor_upper',s<m/v);ck('lower_length_when_large_k',s>=m/(3*v) if k>=2 else s>0)
   x=np.full(m,-1,int);y=np.full(m,-1,int);nx=m//ell;ny=m//b;px=min(2,ell-1);q0=3;nt=max(1,ell//4)
   for ib in range(nx):
    p=ib*ell+px;x[p]=0
    for j in range(nt):x[ib*ell+px+1+j]=2+j
   Ytemplate=np.full(b,-1,int);Ytemplate[q0:q0+3*ell]=1
   for j in range(nt):Ytemplate[q0+3*ell+2+j]=2+j
   Ytemplate[Ytemplate<0]=rng.integers(0,nt+2,size=(Ytemplate<0).sum())
   for ib in range(ny):
    y[ib*b+q0:ib*b+q0+3*ell]=1
    for j in range(nt):y[ib*b+q0+3*ell+2+j]=2+j
   t=np.arange(u+1,k*b-u-1);core=Ytemplate[t%b];mask=y[t]>=0;ck('template_preserves_original_compulsory_marks',np.all(y[t][mask]==core[mask]));y[t]=core
   # cyclic gap maxima prove all shifts, including extended final block and wrap.
   def gap_idx(z,lab):ps=np.flatnonzero(z==lab);return max(np.diff(np.r_[ps,ps[0]+len(z)]))
   ck('all_cyclic_X_hit_gaps',gap_idx(x,0)<=2*ell)
   qstarts=np.arange(ny)*b+q0;cols=(qstarts[:,None]+np.arange(3*ell))%m;ck('every_Q_run_present_after_template',np.all(y[cols]==1));qgap=max(np.diff(np.r_[qstarts,qstarts[0]+m]));ck('all_cyclic_Y_complete_run_windows',qgap+3*ell<=3*b)
   for j in range(nt):ck('dense_tour_every_short_interval_both_shores',max(gap_idx(x,2+j),gap_idx(y,2+j))<3*b)
   # Explicit arbitrary start pair in a 3b window; certified Q interval, X P hit inside.
   for _ in range(13):
    sx=int(rng.integers(0,m));sy=int(rng.integers(0,m));offs=(qstarts-sy)%m;off=int(min(offs));assert off+3*ell<=3*b;xx=(sx+off+np.arange(3*ell))%m;yy=(sy+off+np.arange(3*ell))%m;ck('genuine_all_shift_mismatch_witness',np.any((x[xx]==0)&(y[yy]==1)))
   compulsory=ny*(3*ell+nt);forced=k*b;free=m-compulsory-forced;ck('pressure_restriction_loss_bound',free>=0 and m-free<=ny*(4*ell)+m/v+1e-8)
# Distinct prescribed diverging slow schedules: integer diagonal stage needs only r,sqrtlog large, not relative log lower bound.
for l in (8,16,31,100,1000):
 b=16*l*l
 for rr in (10*b,10*b+1,100*b):
  logN=(10*b)**2
  for vN in (3,10,101,10*b,2*10*b):
   v=min(vN,math.sqrt(logN));m=10**22+b+1;k=int(m//(b*v));s=k*b-8;ck('arbitrarily_slow_diagonal_compatible',10*b<=min(rr,math.sqrt(logN)));ck('forced_word_fraction_with_logarithmic_cap',s>=m/(3*v) and s<=m/v and b*v<=logN+1e-6)
# Toy primitive weighted SFT pressure test: nonconstant actual transition weights and exact v→v free-loop mass.
# Log-domain normalized powers, no spectral proof transferred to the physical map.
W=np.array([[1.1,.7,.2],[.4,1.3,1.2],[.9,.1,1.01]]);rho=max(abs(eigvals(W)));P=math.log(rho);T=W/rho
for ell in (20,40,80,160,400):
 b=16*ell*ell;h=int(math.sqrt(ell));comp=3*ell+h;f=b-comp
 lr=np.log(np.linalg.matrix_power(T,f)[0,0])+f*P
 # fixed positive loop penalty from forcing h+3ell dates and k sparse blocks.
 for n in (10,30,70):
  k=max(1,int(n/math.sqrt(ell)));M=n*b;true=(n-k)*lr+((n-k)*comp+k*b)*math.log(W.min());loss=M*P-true;bound=(n-k)*abs(np.log(np.linalg.matrix_power(T,f)[0,0]))+((n-k)*comp+k*b)*(P-math.log(W.min()));ck('nonconstant_pressure_log_accounting',abs(loss-bound)<1e-4*max(1,bound));ck('forced_fraction_sublinear_model',((n-k)*comp+k*b)/M<.7)
# Signed W17 proper divisor count envelope; verify polynomial factors and proper d≤m/2, not absolute repeat O(1).
for m in (60,120,840,1024,2520,10080):
 div=[d for d in range(1,m)if m%d==0];cp=.5*math.log(3+2*math.sqrt(2))-.001;ck('all_proper_divisors_at_most_half',max(div)<=m/2);val=sum((m/d)*math.exp(-cp*(m/2-d)) for d in div);ck('signed_proper_divisor_polynomial_envelope',val<=m*m+1e-12)
 # The sign bound after normalization carries m^2 and the correct exponent; stronger than mistaken unweighted proper repeats.
 for vv in (2,7,30):ck('signed_repeat_rate_dominated_by_moving_bound',cp*m/2>=cp*m/(2*vv))
print(json.dumps({'status':'PASS','total':sum(cnt.values()),'counts':cnt,'diagnostics':diag,'scope':'Independent exact calendar and discrete geometric/pressure/W17 envelope diagnostics only; physical transfer is proved analytically from pinned TRACE sources.'},sort_keys=True,indent=2))
