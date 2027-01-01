import sys,json,hashlib,math
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
from pathlib import Path
import numpy as np
import sympy as sp
import mpmath as mp
BASE=Path(__file__).resolve().parents[2];D=BASE/'cold_reflection_jan1'
C={};diag={};rng=np.random.default_rng(41390)
def ck(n,b):C[n]=C.get(n,0)+1;assert bool(b),n
def md(n,v):diag[n]=max(float(v),diag.get(n,0))
for p,h in [('closed_unmarked_one_real_bounded_profile_and_clock_rigidity.md','90e158a246a44b3cdba351bcc76ff2fa2bb452971dc5aa4ea3d57a934e3d462b'),('finite_single_height_projective_trace_inverse.md','4ed438be11bb36c1431699b74de2d567c8008383ab9d2cc5e48b6d29e159ef7e')]:
 ck('frozen_source',hashlib.sha256((D/p).read_bytes()).hexdigest()==h)
q,u=sp.symbols('q u');I=sp.I
def ex(x):return sp.expand_complex(x).expand()
def unit(t):return (1+I*t)/(1-I*t)
def cancel(x,var):return sp.cancel(x,var,extension=I)
def coeffs(p,v,n):return [sp.Poly(p,v,extension=I).nth(j) for j in range(n+1)]
# Exact algebraic-circle analog: rational unit spectral labels and radius, arbitrary
# exact anchor and target Mobius change. Same rational degree identity independent of radius.
for N in (2,3,4):
 for rep in range(2):
  lam=[cancel(unit(sp.Rational(j+rep+1,19)),q) for j in range(N)]
  P=sp.prod(1-q/z for z in lam).expand();P=sp.Poly(P,q,extension=I).as_expr()
  g=cancel(1-q*sp.diff(P,q)/(N*P),q);m=cancel(I*(2*g-1),q)
  radius=sp.Rational(4,5);q0=radius*cancel(unit(sp.Rational(rep+1,89)),q);q1=radius*cancel(unit(sp.Rational(rep+2,71)),q)
  a=cancel(m.subs(q,q0),q);b=cancel((m-a)/(m-sp.conjugate(a)),q)
  anchor=cancel(b.subs(q,q1),q)
  ck('nonzero_anchor_exact',anchor!=0)
  c=cancel(b*sp.conjugate(anchor),q)
  # Exact real profile rational function after Schwarz reflection u -> 1/u.
  a0,b0=sp.fraction(cancel(c.subs(q,radius*u),u))
  cc=cancel(a0/b0,u)
  af=sp.Poly(a0,u,extension=I);bf=sp.Poly(b0,u,extension=I)
  def refl(poly):
   return sum(sp.conjugate(poly.nth(j))*u**(N-j) for j in range(N+1))
  R=cancel((a0*refl(bf)+refl(af)*b0)/(2*b0*refl(bf)),u)
  ar,br=sp.fraction(R)
  ck('exact_real_profile_degree_at_most_2N',max(sp.degree(ar,u),sp.degree(br,u))<=2*N)
  # Instead of rounded short-arc numerical interpolation, solve over Q(i).
  # Exact small arc of rational unit points all distinct.
  points=[cancel(unit(sp.Rational(j+2,300+rep)),q) for j in range(4*N+1)]
  values=[cancel(R.subs(u,x),q) for x in points]
  data=sp.Matrix([[x**j for j in range(2*N+1)]+[-y*x**j for j in range(2*N+1)] for x,y in zip(points,values)])
  # DomainMatrix fast exact Gaussian rational nullspace.
  dm=data.to_DM(extension=I);NS=dm.nullspace().to_Matrix()
  ck('exact_nonempty_noiseless_rational_interpolation',NS.rows>=1)
  for v in NS.tolist():
   ap=sum(v[j]*u**j for j in range(2*N+1));bp=sum(v[2*N+1+j]*u**j for j in range(2*N+1))
   ck('exact_4Nplus1_cross_difference_identically_zero',cancel(ap*br-bp*ar,u)==0)
  # Deliberately nonaffine Mobius gauge on physical trace.
  ms=cancel((2*m+3)/(m+2),q);ms0=cancel(ms.subs(q,0),q)
  T=cancel((ms-ms0)/(ms-sp.conjugate(ms0)),q);A,B=sp.fraction(T)
  norm=sp.Poly(B,q,extension=I).nth(0);A=cancel(A/norm,q);B=cancel(B/norm,q)
  av,bv=coeffs(A,q,N),coeffs(B,q,N)
  phases=[cancel(j*bv[j]/((j-N)*av[j]),q) for j in range(1,N) if av[j]!=0]
  ck('exact_nonclock_intermediate_phase',len(phases)>=1)
  t=phases[0];ck('phase_unimodular_exact',cancel(t*sp.conjugate(t)-1,q)==0)
  for j in range(N+1):ck('exact_Euler_linear_ratio_every_coefficient',cancel(j*bv[j]-t*(j-N)*av[j],q)==0)
  ck('exact_original_flat_spectral_denominator_recovered',cancel(B-t*A-P,q)==0)
# Genuine e^{-1/N} height and vacuum normalization on arrays whose all poles escape.
mp.mp.dps=75
for N in (9,41,401,4001):
 for theta in (.5,1.3,2.4):
  # All labels the same chosen far angle: exact stationary origin root here may see vacuum.
  def m(z):return mp.cot((N*mp.mpf(theta)-z)/(2*N))
  mm=m(1j);bm=lambda z:(m(z)-mm)/(m(z)-mp.conj(mm))
  b0=lambda z:(z-1j)/(z+1j)
  # Repeated one-site denominator m is not an automorphism globally, but normalized nearby vacuum chart.
  err=abs((m(0.7+1.5j)-mp.re(mm))/mp.im(mm)-(0.7+1.5j))
  ck('vacuum_normalized_cotangent_approaches_z',err<=40/N)
  for t in (0.,.2,.7,1.,2.,-3.):
   ob=mp.re(bm(t+1j)*mp.conj(bm(1+1j)));vac=mp.re(b0(t+1j)*mp.conj(b0(1+1j)))
   ck('vacuum_projective_profile_limit',abs(ob-vac)<=40/N)
   ck('sharp_Schwarz_Pick_profile_bound',abs(ob)<=abs(t)/(mp.sqrt(5)*mp.sqrt(t*t+4))+mp.mpf('1e-60'))
  md('scaled_raw_vacuum_chart_error',err*N)
# Infinite periodic non-clock two-site list: equal transformed residues fails,
# although strict level interlacing succeeds. Compare true clock where residue flat.
for frac in (.13,.21,.33,.41,.5):
 L=4*np.pi
 def m(t):return 2*np.pi/L*(1/np.tan(np.pi*(0-t)/L)+1/np.tan(np.pi*(L*frac-t)/L))
 def der(t):return 2*(np.pi/L)**2*(1/np.sin(np.pi*t/L)**2+1/np.sin(np.pi*(L*frac-t)/L)**2)
 from scipy.optimize import brentq
 for lev in (-3,-.4,0.,.8,2.):
  a=brentq(lambda x:m(x)-lev,1e-8,L*frac-1e-8);b=brentq(lambda x:m(x)-lev,L*frac+1e-8,L-1e-8)
  ck('nonaffine_level_strict_interlaces',0<a<L*frac<b<L)
  ra,rb=1/der(a),1/der(b)
  if frac==.5:ck('clock_level_residues_equal',abs(ra-rb)<1e-10)
  else:ck('nonclock_level_interlacing_alone_not_flat',abs(ra-rb)>1e-5)
print(json.dumps({'status':'PASS','checks':sum(C.values()),'counts':C,'diagnostics':diag},indent=2,sort_keys=True))
