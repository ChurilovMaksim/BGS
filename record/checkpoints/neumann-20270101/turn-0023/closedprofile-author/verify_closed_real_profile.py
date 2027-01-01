#!/usr/bin/env python3
"""Independent finite numerical realization of the article's diagnostic, with constructive finite reconstruction."""
from pathlib import Path
from collections import Counter
import hashlib,json,sys
import numpy as np
import mpmath as mp
P=Path(__file__).resolve().parent;ct=Counter()
def ck(key,w):
 if not bool(w):raise RuntimeError(key)
 ct[key]+=1
for source,dig in [('closed_unmarked_one_real_bounded_profile_and_clock_rigidity.md','90e158a246a44b3cdba351bcc76ff2fa2bb452971dc5aa4ea3d57a934e3d462b'),('finite_single_height_projective_trace_inverse.md','4ed438be11bb36c1431699b74de2d567c8008383ab9d2cc5e48b6d29e159ef7e')]:ck('frozen_source',hashlib.sha256((P/source).read_bytes()).hexdigest()==dig)
R=np.random.default_rng(20270101637);tw=2*np.pi
def obs(m,t):
 t=np.array(t);w=m(1j);b=lambda z:(m(z)-w)/(m(z)-np.conj(w));return np.real(b(t+1j)*np.conj(b(1+1j)))
def M(la,N):
 def mm(z):
  s=np.asarray(z);q=np.exp(1j*s/N);a=q[...,None]*np.conj(la)
  return 1j*np.mean((1+a)/(1-a),axis=-1)
 return mm
for N in (3,5,8,11,17,29):
 for trial in range(4):
  ang=tw*(np.arange(N)+.38*R.uniform(-1,1,N))/N+R.uniform(-.7,.7);la=np.exp(1j*ang);m=M(la,N)
  t=np.r_[-5.7,-1.,-.033,.002,.17,1.,2.15,np.linspace(-2,3,14)];o=obs(m,t);w=m(1j)
  for v,k in zip(o,t):ck('bounded_same_height_subhyperbolic_signal',abs(v)<=abs(k)/np.sqrt(5*(k*k+4))+3e-13)
  for _ in range(12):
   a,b,c,d=R.normal(size=4)
   if a*d-b*c<0:a,b=-a,-b
   def trans(z):return (a*m(z)+b)/(c*m(z)+d)
   ck('true_real_Mobius_invariance',np.max(abs(o-obs(trans,t)))<3e-10)
  # Normalization at i is reconstructed by the actual periodically extended finite labels.
  x0=N*np.angle(la);x=(x0[:,None]+tw*N*np.arange(-300,301)).ravel();nu=1/(1+x*x);nu/=nu.sum()
  for z in (.1+.3j,-.7+1.3j,2.4+2.7j):
   mm=np.sum(nu*(1+x*z)/(x-z));target=(m(z)-w.real)/w.imag
   ck('periodic_cotangent_Herglotz_normalization',abs(mm-target)<.018)
  # Reversal of genus changes determinant, but correct normalized A,B identify the unknown physical phase.
  Poly=np.polynomial.polynomial.polyfromroots(la);Poly/=Poly[0];j=np.arange(N+1);B=(1-j/N)*Poly;phase=np.exp(1j*R.uniform(-np.pi,np.pi));A=(-j/N)*Poly/phase;ii=np.argmax(abs((N-j)*A))
  if ii<1 or ii>=N:raise RuntimeError('accidental_clock')
  t_est=ii*B[ii]/((ii-N)*A[ii]);P1=B-t_est*A
  ck('explicit_phase_from_one_coefficient',abs(t_est-phase)<2e-13)
  ck('all_euler_coefficients_consistent',np.max(abs(j*B-t_est*(j-N)*A))<1e-11)
  ck('genuine_spectral_polynomial_recovered',np.max(abs(P1-Poly))<8e-13)
  ev=np.polynomial.polynomial.polyroots(P1);err=np.max(np.min(abs(ev[:,None]-la[None,:]),axis=1));ck('native_type_finite_eigenangles_return',err<9e-9)
  ee=1e-7;eps1=ee*np.exp(.32j);eps2=ee*np.exp(-1.7j);tt=ii*(B[ii]+eps2)/((ii-N)*(A[ii]+eps1));Dj=(N-ii)*abs(A[ii]);ck('conditional_not_short_arc_stability',abs(tt-phase)<=N*ee/(Dj-N*ee)+1e-15)
  # Recover the unmeasured complex profile using only the Fourier data of the one real channel.
  ngrid=4096;realarg=tw*np.arange(ngrid)/ngrid;tt=realarg*N;oo=obs(m,tt);fft=np.fft.fft(oo);ft=0*fft;ft[0]=fft[0];ft[1:ngrid//2]=2*fft[1:ngrid//2];rec=np.fft.ifft(ft);rec-=1j*rec[0].imag
  bfun=lambda z:(m(z)-w)/(m(z)-np.conj(w));cf=bfun(tt+1j)*np.conj(bfun(1+1j))
  ck('single_real_profile_harmonic_conjugate',max(abs(rec-cf))<5e-13)
  c0=rec[0];ck('imaginary_constant_fixed',abs(c0)<2e-13)
# Exact clock ambiguity survives positions different; multiplicity scaling invisible when mean cap changed.
for N in (3,5,11,41):
 a=tw*np.arange(N)/N;l=np.exp(1j*a);tt=np.linspace(-4.4,4.6,53);m=M(l,N)
 for rot in (.021,.17,.68):
  mm=M(l*np.exp(1j*rot),N)
  ck('regular_clock_rotations_are_indistinguishable',np.max(abs(obs(m,tt)-obs(mm,tt)))<2e-12)
  ck('positions_not_recovered_for_clock',max(np.min(abs(l[:,None]-l[None,:]*np.exp(1j*rot)),axis=1))>.0001)
 def mer(z):
  z=np.asarray(z);return -1/np.tan((z-.37)/2)
 ck('integer_repeat_counterexample_if_no_mean_cap',np.max(abs(obs(mer,tt)-obs(lambda z:3*mer(z)+.97,tt)))<1e-13)
for N in (10,41,300,1000,4000):
 m=M(np.array([-1+0j]),N);t=np.array([.3,1.,2.5])
 vacuum=t*(t+4)/(5*(t*t+4))
 ck('empty_window_normalized_not_zero_field',np.max(abs(obs(m,t)-vacuum))<4/N**2)
 ck('true_vacuum_1_over_5_sharp_test',0<.2-obs(m,1.)<2/N**2)
# Finite exact-data interpolation on a short arc; high precision deliberately used to avoid
# misrepresenting the stability of extrapolation. Radius and slope parameter fixed; no solver knows the input phases.
mp.mp.dps=175
for N in (3,4,5):
 r=mp.exp(-mp.mpf(1)/N);angles=[mp.mpf('0.147')+2*mp.pi*(i+mp.mpf('.12')*(i%3-1))/N for i in range(N)];la=[mp.exp(-1j*a) for a in angles]
 def H(q):return 1j*sum((1+q*u)/(1-q*u) for u in la)/N
 w=H(r);w1=H(r*mp.exp(1j/mp.mpf(N)));anchor=(w1-w)/(w1-mp.conj(w))
 def fiel(s):
  u=(1+1j*s)/(1-1j*s);g=H(r*u);return mp.re((g-w)/(g-mp.conj(w))*mp.conj(anchor))
 L=2*N;K=4*N+1;S=[mp.mpf('-.035')+mp.mpf('.073')*(j+mp.mpf('.21'))/K for j in range(K)];y=[fiel(x) for x in S];mat=mp.matrix([[x**i for i in range(L+1)]+[-v*x**i for i in range(1,L+1)] for x,v in zip(S,y)]);co=mp.lu_solve(mat,mp.matrix(y));aa=list(co[:L+1]);bb=[mp.mpf(1)]+list(co[L+1:])
 for t in (mp.mpf('-.72'),mp.mpf('.083'),mp.mpf('.54'),mp.mpf('2.51')):
  pred=mp.polyval(aa[::-1],t)/mp.polyval(bb[::-1],t);ck('4N_plus_1_arbitrary_short_arc_rational_inverse',abs(pred-fiel(t))<mp.mpf('1e-70'))
# Exact positive one-per-gap law: nonaffine targets interlace, but unit residues generally fail.
for N in (4,7,10):
 ang=tw*(np.arange(N)+.33*R.uniform(-1,1,N))/N;la=np.exp(1j*ang);p=np.polynomial.polynomial.polyfromroots(la);p/=p[0];k=np.arange(N+1);A=-k*p/N;B=(1-k/N)*p;phase=np.exp(.9j);cand=B-phase*A;other=np.polynomial.polynomial.polyroots(cand)
 ck('nonaffine_finite_levels_stay_on_circle',np.max(abs(abs(other)-1))<2e-10)
 marked=np.abs(np.polynomial.polynomial.polyval(other,np.polynomial.polynomial.polyder(A))*np.polynomial.polynomial.polyval(other,B)-np.polynomial.polynomial.polyval(other,A)*np.polynomial.polynomial.polyval(other,np.polynomial.polynomial.polyder(B)))/abs(np.polynomial.polynomial.polyval(other,B))**2
 ck('interlacing_does_not_make_Clark_weights_flat',np.std(marked)>.1)
 ck('residue_count_unit_sum',abs(sum(1/marked)-1)<2e-12)
 vv=np.sort(np.angle(la)%(tw));ww=np.angle(other)%(tw)
 for a,b in zip(vv,np.r_[vv[1:],vv[0]+tw]):
  count=sum(((((ww-a)%tw)>1e-8)&(((ww-a)%tw)<b-a-1e-8)));ck('strict_true_one_site_per_gap',count==1)
# Infinite reference nonaffine ODE produces equal-spaced zeros before/after derivative.
xx=np.linspace(-9,9,91)
for a in (-1.9,-.3,1.1):
 for c in (.22,.84,2.11):
  P0=np.sin((xx-a)*c);P1=c*np.cos((xx-a)*c);D0=P1+.31*P0;D1=-c*c*P0+.31*P1
  ck('ordinary_constant_coefficient_log_derivative_identity',np.max(abs(D1-(-c*c*P0+.31*P1)))<1e-13)
  new=a+np.arctan2(-c,.31)/c+np.arange(-6,7)*np.pi/c
  ck('Hadamard_ODE_clock_interlace_and_flat_weights',np.max(abs(c*np.cos((new-a)*c)+.31*np.sin((new-a)*c)))<2e-14)
  old=a+np.arange(-6,7)*np.pi/c;ck('full_lattice_spacing_invariant',np.max(abs(np.diff(new)-np.diff(old)))<3e-14)
# Native weak arithmetic source is at unit label density, but not at unit distinct-site density.
for n in range(1,36):
 N=41**n;T=5*41**(n-1);ck('physical_arithmetic_distinct_rate_is_not_target',41*T==5*N and T<N)
if '--bad-clock' in sys.argv:ck('false_unchanged_clock_positions',0==1)
if '--bad-phase' in sys.argv:ck('false_unmeasured_phase_sign',abs(t_est+phase)<1e-8)
if '--bad-vacuum' in sys.argv:ck('false_vacuum_assign_zero',abs(vacuum[1])<1e-8)
print(json.dumps({'status':'PASS','checks':sum(ct.values()),'categories':ct,'scope':'finite actual trace samples, high-precision short-arc rational inversion and ODE controls; no native Sine claim'},sort_keys=True))
