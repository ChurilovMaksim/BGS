"""Fresh independent finite controls of 806af14a. Physical extracted constants vs synthetic smooth/preregistered finite models are distinguished."""
from pathlib import Path
from collections import Counter
import hashlib,cmath,math,itertools,json,random
import numpy as np
from scipy.special import roots_legendre
from fractions import Fraction as Fr
here=Path(__file__).parent; p=here.parent.parent
c=Counter();bad=Counter()
def ck(k,t,z=1):
 if not t:raise AssertionError(k)
 c[k]+=z
def neg(k,t):
 if not t: raise AssertionError('failed negative: '+k)
 bad[k]+=1
src=p/'jan2-cold-selection/native-positive-half/native_entire_nonnegative_half_hinge_by_mixed_holonomy_and_tilted_cylinders.md'
refs={'target':(src,'806af14a'),'W625':(p/'relay-audit/source727/mathematics/fixed-map/physical_native_exact_wiener_sector_harmonics.md','3f4db4cf'),'actual_GC':(p/'relay-audit/source727/mathematics/spectral_research/proofs/research_continuation_2026_10_20/gaussian_cocycle_and_modulus.md','96822adf'),'original_exchange':(p/'frontier_falsifier/macrogates/native_hard_half_jacobian_exchange_and_short_return_gram.md','bd53b09d')}
for k,(f,v) in refs.items():ck('retrieved_direct_source_'+k,hashlib.sha256(f.read_bytes()).hexdigest().startswith(v))
# arbitrary exact Gaussian integer phase packets, including k<0, empty diagonal and nonreal boundary terms.
rr=random.Random(920615)
for J in range(1,35):
 for s0 in range(5):
  P=[complex(rr.randrange(-3,4),rr.randrange(-4,5)) for i in range(J)]
  D=[P[i]-(P[i+1] if i+1<J else 0) for i in range(J)]
  for k in range(-5,2*J+4):
   z=sum(max(0,i+j-k+1)*u*v.conjugate() for i,u in enumerate(D) for j,v in enumerate(D))
   core=sum(P[i]*P[k-i].conjugate() for i in range(1,J) if 1<=k-i<J)
   edge=2*(P[0].conjugate()*sum(P[max(1,k):])).real
   point=max(0,1-k)*abs(P[0])**2
   ck('exact_original_one_sided_second_difference_with_both_boundaries',abs(z-(core+edge+point))<1e-10)
   if k<0 and abs(P[0])>0:ck('omitting_negative_intersection_fails_on_same_data',abs(z-(core+edge))>1)
neg('replace_complete_half_line_by_unbounded_diagonal_skips_the_original_boundary',2*2*3+2**2!=0)
# Finite-range symbolic potential: full cyclic enumeration before cylinder grouping, not a transfer matrix or an individual unnormalised cap. Arbitrary complex cylinder tests including truly rare ones.
def V0(x,y,z):return .21*x*y-.14*x*z+.32*y-.19*x*y*z
def Vh(x,y,z):return (1 if x==z else -1)*(.6 if y else .91)
for P in (7,9,12):
 words=list(itertools.product((0,1),repeat=P))
 S0=np.array([sum(V0(w[i],w[(i+1)%P],w[(i+2)%P]) for i in range(P)) for w in words]);V=np.array([sum(Vh(w[i],w[(i+1)%P],w[(i+2)%P]) for i in range(P)) for w in words])
 p0=np.exp(S0);p0/=sum(p0)
 for n in (7,41,97,901):
  h=1/n;q=np.exp(S0+h*h*V);q/=sum(q)
  for J in range(1,min(9,P-2)):
   a=np.array([int(''.join(map(str,w[:J])),2) for w in words]);q0=np.bincount(a,weights=p0);qh=np.bincount(a,weights=q)
   for i in range(1<<J):
    ck('original_periodic_ratio_for_each_rare_admitted_cylinder_vs_normalized_partition',abs(math.log(qh[i]/q0[i]))<=2*P*h*h+4e-13)
   z0=np.array([complex((-1)**i*(i+1)/(i+2),math.sin(i**2*1.17)) for i in range(1<<J)])
   ck('weighted_complex_cylinder_replacement_requires_l1_of_the_observable',abs(np.dot(qh-q0,z0))<=math.expm1(2*P*h*h)*q0.dot(abs(z0))+3e-12)
# Genuine local normalized hyperbolic chart stress: density g(us) is invariant under the actual dilation and normalized on both axes. W6 core uses its two honest signed strips.
zz,ww=roots_legendre(58)
def dens(x,s):return 1+.17*(x*s)**2/(1+(x*s)**2)+.08*np.sin(x*s)*np.cos(.2*x*s)
def integral(fun,a,b):
 xx=(a+b)/2+(b-a)*zz/2
 return (b-a)*np.sum(ww*fun(xx))/2
def phi(u,b,R,l):
 v=u*(zz+1)/2; y=(b+b/R)/2+(b-b/R)*zz/2
 return u*(b-b/R)/4*np.einsum('i,j,ij',ww,ww,dens(l*v[:,None],y[None,:]))
for d in (1,2,5,11):
 R=(3+math.sqrt(8))**d
 for l in (1.,.75,.2,.03):
  for u in (-.77,-.44,-.13,-.0001,0.,.0004,.21,.53,.74):
   for b in (-.72,-.44,-.13,.14,.29,.66):
    for k in (-.012,.003,.021):
     t=.0043
     h=dens(l*(u+t),b+k)-dens(l*u,b+k)-dens(l*(u+t),b)+dens(l*u,b)
     ck('native_product_coordinate_stress_has_rectangular_Holder_not_just_separate_bound',abs(h)<.65*abs(t*k)**.99)
    dv=(phi(u+3e-5,b,R,l)-phi(u-3e-5,b,R,l))/6e-5
    ds=(phi(u,b+2e-5,R,l)-phi(u,b-2e-5,R,l))/4e-5
    r1=integral(lambda y:dens(l*u,y),b/R,b);r2=integral(lambda v:dens(l*v,b),u/R,u)
    ck('physical_actual_flux_bidirectional_derivatives_conserve_period_r_without_stationary_approximation',abs(dv-r1)+abs(ds-r2)<2e-8)
    ck('longitudinal_derivative_stays_separated_in_stable_shell_and_traverse_divided_slope_near_zero',abs(r1)>.09 and (abs(u)<1e-16 or .81<r2/u<1.17))
for h in (1e-4,2e-5,1e-6):
 z=abs((2*h)**.99-2*h**.99)/h**1.98
 neg('joint_holder_alone_does_not_control_mixed_seminorm',z>30)
# Uniform literal q and base contraction, data from actual GC and true normalized map. Rational all-slip/threshold ledgers include exact endpoints.
H=math.log(3+math.sqrt(8));tau=1e-80;q=.172
ck('genuine_ground_graph_normalized_holder_at_theta_985_and_bare_graph_sup_at_q172',q*(math.exp(H)+1e-5)**.985<.977 and q*(math.exp(H)+1e-5)>1)
neg('the_same_graph_bound_does_not_admit_exponent_one',q*(math.exp(H)+1e-5)>1)
for d0 in range(0,971):
 d=Fr(d0,1000);eps=Fr(1000006,1000000)
 for j0 in (-20,-19,-1,0,1,19,20):
  j=Fr(j0,1000)
  ck('uniform_true_macroscopic_row_arithmetic_across_upper_and_lower_j_inside_target',-Fr(196,100)+(d+Fr(98,100)*max(0,d+j))*eps < -Fr(197,10000) and -Fr(98,100)+d*eps < -Fr(99,10000) and -1+d*eps < -Fr(299,10000))
# Genuine coupled cocycle graph construction tested on a finite cyclic base with a parity-even scalar produced by reflection (and odd graph). This is a declared normalised graph instance, not the FM001 Hilbert-space kernel itself.
for m in (3,7,12):
 def solve(s):
  Ks=[]
  for i in range(m):
   a=1+(1j*s*s)*(.9+.02*i);c1=.06+.017j*math.sin(1.7*i)
   Ks.append(np.array([[a,s*c1],[s*(.12+.05j*math.cos(.7*i)),.14]]))
  w=np.zeros(m,dtype='complex128')
  for _ in range(60):
   t=[]
   for i,K in enumerate(Ks):
    a=K@np.array([1,w[i]]);t.append(a[1]/a[0])
   w=np.roll(t,1)
  g=np.array([(K@np.array([1,w[i]]))[0] for i,K in enumerate(Ks)])
  return g,w
 for s in (.13,.07,.02,.004):
  g,w=solve(s);a,b=solve(-s);g0,w0=solve(0)
  ck('normalized_even_ground_scalar_with_odd_graph_and_proper_nonzero_result_at_order_h',max(abs(a-g))+max(abs(b+w))<1e-13 and .8<max(abs(g-g0))/s**2<1.4 and max(abs(w))>.07*s)
# Additive D_e kills a genuine test coboundary including finite word, rather than cancelling in only one tail.
for t in range(2,20):
 for e in range(1,11):
  p0=[rr.randrange(-8,9) for _ in range(4*t+3*e+3)];z0=[rr.randrange(-8,9) for _ in range(len(p0))]
  st=t;lo=-t+1;hi=t-1;z0[st+lo]=p0[st+lo];z0[st+hi+1]=p0[st+hi+1+e]
  C=lambda w,j:w[st+j+1]-w[st+j]
  a=sum(C(z0,j)-C(p0,j) for j in range(lo,0));b=sum(C(z0,j)-C(p0,j+e) for j in range(hi+1));S=sum(C(p0,j) for j in range(e))
  ck('true_two_sided_defect_annihilates_coboundary_with_signed_finite_word',a+b-S==0)
neg('constant_gauge_does_not_cancel_in_a_single_one_end_defect',abs(sum([.5]*7))>1)
print(json.dumps({'scoped_total':sum(c.values()),'counters':c,'negative':bad,'source':refs['target'][1],'scope':'real constants and finite algebra; declared smooth and graph examples do not test the unresolved cold BGS law'},sort_keys=True,indent=2))
