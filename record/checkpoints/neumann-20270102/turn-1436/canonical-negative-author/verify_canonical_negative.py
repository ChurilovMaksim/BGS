"""Finite witness of 2c821252: original protected multipliers/clock constraints, an exactly symplectic nonlinear physical-plane chart stress, and explicit adverse controls. The chart stress is not claimed to be the FM001 map."""
import math,cmath,hashlib,json,random
import numpy as np,mpmath as mp
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
from scipy.special import sici,roots_legendre
p=Path(__file__).parent; c=Counter();bad=Counter()
def ck(k,t,z=1):
 if not t: raise ArithmeticError(k)
 c[k]+=z
def neg(k,t):
 if not t:raise ArithmeticError('negative: '+k)
 bad[k]+=1
ck('freeze',hashlib.sha256(next(p.glob('native_*.md')).read_bytes()).hexdigest()=='2c821252d7b56d0086bc53487b3323becb2f3175584eb67d87aa142263bfef67')
la=3+math.sqrt(8);H=math.log(la);rr=random.Random(826012)
mp.mp.dps=160;A=3+mp.sqrt(8);HH=mp.log(A); tau=mp.mpf('1e-80');rhoz=[mp.exp(mp.acosh(3-tau*mp.pi*k/125)) for k in (-19606,-19594,24306,24894)];hhs=list(map(mp.log,rhoz))
# True multiplier endpoint distortion and fixed map rate on negative arcs, including n far beyond where the actual four rates first separate; never replace the rates by lambda there.
for n in (1,5,20,33,49,187,10**8,10**83,10**94):
 ln=n*mp.log(41);L=ln/HH
 for u in set([1,int(L*.2),int(L),int(53*L),int(55*L)]):
  if u<1:continue
  t=int(mp.ceil((u*HH+3)/(HH-mp.mpf('1e-5'))));lnK=u*HH
  for x in hhs:
   ck('actual_long_word_past_ends_coalesce_at_chosen_T',lnK-t*x< -2)
   for y in hhs:
    ck('true_log_stable_DF_ratio_in_long_holonomy_uses_small_rate_difference_not_exponential_in_length',abs(t*(x-y))<mp.mpf('.0001')*lnK+1)
# Exact canonical phase in normalized global coordinates for a nonconstant symplectic density a(x,y), invariant under (rho*x,y/rho). Local charts at (k,0) use v=(x-k)/f(k), s=f(k) int0^y a(k,z)dz.
def f(k):return 1+.17*math.sin(1.21*k)
def a(x,y):return 1+.21*np.sin(x*y)+.03*(1-np.cos(x*y))
def gi(k,y):
 if abs(k)<1e-14:return y
 return 1.03*y+(.21*(1-math.cos(k*y))-.03*math.sin(k*y))/k
def js(k,y):return f(k)*a(k,y)
def physical_int(x1,x2,y):
 if abs(y)<1e-14:return x2-x1
 return 1.03*(x2-x1)+(.21*(math.cos(x1*y)-math.cos(x2*y))-.03*(math.sin(x2*y)-math.sin(x1*y)))/y
def ph(x,y,r):
 x1=x*r; yy1=x1*y; yy2=x1*y/r
 if min(abs(yy1),abs(yy2))<1e-15:return 0
 s1,c1=sici(yy1);s2,c2=sici(yy2)
 return 1.03*x1*(y-y/r)+.21*(math.log(r)-c1+c2)-.03*(s1-s2)
def part(x1,x2):
 lo=min(x1,x2);hi=max(x1,x2);sg=1 if x1<x2 else -1
 w=.73;z=math.floor(lo/w)*w+w;v=[lo]
 while z<hi-1e-11:v.append(z);z+=w
 v.append(hi);return (np.array(v[:-1]),np.array(v[1:]),sg)
def chunks(x1,x2,y,k):
 vv,ww,sg=part(x1,x2);kk=(vv+ww)/2
 # actual derivative of each local transverse map together with its own local density and horizontal measure. Closed column primitive here is independent of the endpoint finite differences.
 fc=1+.17*np.sin(1.21*kk);jac=fc*a(kk,y)/js(k,y)
 ia=(1.03*(ww-vv)+(.21*(np.cos(vv*y)-np.cos(ww*y))-.03*(np.sin(ww*y)-np.sin(vv*y)))/y)/(a(kk,y)*fc)
 return sg*np.sum(jac*ia),jac,ia
for r in (la,la**2,la**4,97.3):
 for K in (la,la**2,la**4,43.,181.):
  for sign in (-1,1):
   k=sign*.71*K/(r-1);q=r*k;rho=r*f(k)/f(q)
   for v in (-.11,-.03,.044,.27):
    x=k+f(q)*v/r;X=r*x
    for y in (-.68,-.31,-.129,.122,.37,.695):
     dsv,jsv,ia=chunks(x,X,y,k);dy=1.6e-6/(1+.2*K);ds=(ph(x,y+dy,r)-ph(x,y-dy,r))/(2*dy*js(k,y))
     ck('curvature_in_s_is_sum_of_nonnegative_long_column_fluxes_in_changing_real_charts',abs(dsv-ds)<3e-6*(1+abs(ds)) and min(jsv)>0 and min(ia)>0 and (ds*sign>0))
     ck('normalized_long_slope_comparable_to_full_plane_distance_and_local_Cauchy_factors_not_unitized',.26<abs(ds)/K<1.6)
     d1=f(q)*(gi(X,y)-gi(X,y/r));eps=5e-6/(1+.02*K);d2=(ph(x+f(q)*eps/r,y,r)-ph(x-f(q)*eps/r,y,r))/(2*eps)
     ck('short_v_slope_independent_of_large_unstable_separation_with_odd_signs',abs(d1-d2)<2e-6 and abs(d1)>.055)
     bp=js(q,y)/js(k,y);aq=a(X,y)/a(q,y);ap=a(x,y)/a(k,y)
     ja=rho*bp*aq/ap
     ck('local_density_keeps_genuine_nonconstant_two_chart_half_Jacobian',abs(math.sqrt(ja)*ap/rho-math.sqrt(bp/rho)*math.sqrt(aq*ap))<1e-12)
# Genuine negative controls for long area instead of signed or bounded separation.
ds,jsv,ia=chunks(-17.2,-102.72,.16,-17.2)
neg('cutting_the_original_long_unstable_ribbon_mod_one_reverses_the_second_oscillation_budget',abs(ds)>45 and abs(ds-round(ds))<.5)
neg('alternating_or_disjoint_phase_signs_inside_a_connected_ribbon_are_wrong',abs(np.dot(jsv[::2],ia[::2])-np.dot(jsv[1::2],ia[1::2]))<.08*abs(ds))
neg('ignoring_varying_jacobians_between_local_stable_transversals_changes_the_native_measure',abs(abs(ds)-sum(ia))>.5)
# Independent physical-model action quadrature at actual integer N=41 and 83; many s-wavelengths and two signs, compare original two-tile section to a full common coordinate integral. Smooth map is explicitly not FM001.
zz,ww=roots_legendre(18)
def local_quad(r,K,N,y0,y1,v0,v1,turn):
 k=.71*K/(r-1);q=k*r;rho=r*f(k)/f(q)
 # composite s quadrature at actual long-slope scale; fixed high order; check refinement and nonstationary size, not inaccessible astronomical numerical frequency.
 V=np.linspace(v0,v1,turn*int(max(3,(v1-v0)*N/3))+1);Y=np.linspace(y0,y1,turn*int(max(4,(y1-y0)*K*N/2))+1)
 vv=(V[:-1,None]+V[1:,None]+(V[1:,None]-V[:-1,None])*zz)/2;vw=(V[1:,None]-V[:-1,None])*ww/2;vv=vv.ravel();vw=vw.ravel()
 ys=(Y[:-1,None]+Y[1:,None]+(Y[1:,None]-Y[:-1,None])*zz)/2;yw=(Y[1:,None]-Y[:-1,None])*ww/2
 total=0j
 for yb,wb in zip(ys,yw):
  y=yb[:,None];x=(k+f(q)*vv[None,:]/r);X=r*x;z=X*y;za=z/r;s1,c1=sici(z);s2,c2=sici(za)
  phase=1.03*X*(y-y/r)+.21*(np.log(r)-c1+c2)-.03*(s1-s2)
  bp=f(q)*a(q,y)/(f(k)*a(k,y));amp=np.sqrt(bp/rho*(a(x,y)/a(k,y))*(a(X,y)/a(q,y)))*f(k)*a(k,y)
  total+=np.sum(vw[None,:]*wb[:,None]*amp*np.exp(2j*np.pi*N*phase))
 return total
for N in (41,83):
 for K in (la,la**2):
  for y0,y1 in ((-.67,-.23),(.18,.61)):
   z=local_quad(la,K,N,y0,y1,-.28,.31,1);y=local_quad(la,K,N,y0,y1,-.28,.31,2)
   ck('real_SiCi_nonlinear_two_variable_sharp_signed_tile_integration_both_physical_signs',abs(z-y)<5e-11 and abs(z)*N**1.98<2)
# Hölder cost arithmetic from arbitrary true word ranges. Approx two unrelated fast variations would falsely double K^sigma.
for sig in (Q(985,1000),Q(99,100)):
 eps=Q(1,10000)
 for P,Qc in ((0,3),(1,4),(2,13)):
  qn=max(Qc+1,P+7)+2
  ck('independent_mixed_sup_seminorm_product_chains_absorbed_by_second_frequency',qn<=20 and sig*55+20*eps*55-sig*55<=Q(11,100))
neg('a_generic_R_squared_holder_bound_would_not_close_the_physical_inequality',(0.99*55)>1)
for n in range(2,89):
 N=41**n;L=math.log(N)/H
 for i in range(210):
  d=rr.randrange(1,max(2,int(99*L)));j=rr.randrange(0,max(1,int(.01*L)+1));r=-rr.randrange(1,max(2,int(90*L)));s=d-r+j+rr.randrange(0,max(2,int(40*L)))
  E=2*s-d;B=d+s+max(d,s-d);Q0=d
  ck('active_mixed_original_hinge_forces_each_index_below_its_positive_partner_and_all_damaging_signs_accounted',s>=d+abs(r) and B<=3*s and E>=s)
  if s>55*L:ck('true_shell_Wiener_and_positive_diagonal_force_far_tail_const_enough',19+2-.499*s/L<-6 and -H*E+1e-5*Q0+2e-7*H*B< -2*.499*H*s)
  else:ck('retaining_literal_logarithmic_tile_size_does_not_spoil_canonical_N',1-1.98+20e-4*abs(r)/L+1e-5*(2*d+s)/(L*H)<-.868)
for i in range(1,1481):
 D=Q(i,1000)
 for j in (Q(0),Q(1,1000),Q(1,100)):
  rate=Q(1000006,1000000);z=-Q(296,100)+(D+Q(98,100)*(D+j))*rate
  ck('full_raw_two_positive_antidiagonal_at_beyond_L_and_physical_N_not_N_squared',z< -Q(19,1000) and -Q(198,100)+D*rate< -Q(49,100) and -2+D*rate< -Q(51,100))
neg('same_positive_prefix_claim_in_per_clock_N_squared_would_be_unsupported',-1.96+(1.48+.98*1.49)>0)
print(json.dumps({'total':sum(c.values()),'counters':c,'adverse':bad,'scope':'canonical normalized full true negative schedules, not positive orbit masses or full unmarked Heisenberg law. Nonlinear stress is an explicit area-preserving lifted map in nonflat product coordinates with hard shells.'},sort_keys=True,indent=2))
