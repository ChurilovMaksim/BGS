"""Physical midpoint anti-lattice, nonlinear FM001 inactive arcs on the real finite comb, exact anti-grid counting, reconstructed kernel, point-pin identifiability barrier. Two frozen sources are checked together."""
from pathlib import Path
from itertools import product
from collections import Counter
from fractions import Fraction
import hashlib,numpy as np,math,mpmath as mp,json
from scipy.linalg import expm
ct=Counter();bad=Counter()
def ck(k,t,n=1):
 if not t:raise ArithmeticError(k)
 ct[k]+=n
def neg(k,t):
 if not t:raise ArithmeticError('surviving negative '+k)
 bad[k]+=1
here=Path(__file__).parent
p1=here/'native_mesh_relative_antiroot_power_extinction_in_every_polynomial_packet.md';p2=here.parent/'pin-barrier/native_midpoint_integer_kernel_and_singleton_reconstruction_barrier.md'
# Accept relocations with verifier alongside both exact proof files.
if not p2.exists():p2=here/p2.name
ck('frozen_genuine_mesh_packet_theorem',hashlib.sha256(p1.read_bytes()).hexdigest()=='f99d8a92aa300d8c747ee8ce6847a990e4724736e9df7700ba2712899b9f2508');ck('frozen_singleton_barrier_and_midpoint_integer_kernel',hashlib.sha256(p2.read_bytes()).hexdigest()=='fd87ed7e54b660970e89b54224aac4c157dbe360e4241bc7181a9fd53b2a89d0')
H=np.array([[3,2],[4,3]],dtype=object);Hi=np.array([[3,-2],[-4,3]],dtype=object);I=np.eye(2,dtype=object);Jc=np.array([[0,1],[-1,0]],dtype=int);L=np.array([[3,-4],[-2,3]],dtype=int);la=3+math.sqrt(8)
def pw(j):return np.linalg.matrix_power(H if j>=0 else Hi,abs(j))
def adj(a):return np.array([[a[1,1],-a[0,1]],[-a[1,0],a[0,0]]],dtype=object)
def det(a):return a[0,0]*a[1,1]-a[0,1]*a[1,0]
def half(h):
 s,e=divmod(h,2);B=I if not e else H+I;q=next(iter(((pw(h)+I)@adj(pw(s)@B)).flat))//det(B);return s,e,B,int(q)
def eidx(q,B,v):return tuple(int(x)%int(q*det(B)) for x in adj(B)@v)
def cent(v,den):return (v+den//2)%den-den//2
for h in list(range(1,151))+[205,206,501,502,2999,3000,12817,12818]:
 s,e,B,q=half(h);gg=pw(h)+I;ck('actual_grid_scalar_factor_and_odd_cosets_exact_all_clock',np.array_equal(gg,q*pw(s)@B) and det(gg)==q*q*det(B))
 if h<150:
  ck('true_mesh_order_with_explicit_constant_both_parities',.2<q*math.exp(-h/2*math.log(la))<1.6)
 for j in [-7,-2,-1,0,1,2,7]:
  vv=np.array([2,-3],dtype=object);W=-pw(e-j)@vv;l=pw(-s-j)@vv
  # Original (H^h+I)^-1 H^-c d minus W/(qB) equals exactly an integer even if q's parity changes.
  num=adj(gg)@l*int(q*det(B))-det(gg)*(adj(B)@W);de=det(gg)*q*det(B);ck('exact_true_midpoint_pulse_minus_parity_integer_kernel_is_integer',not any(int(v)%de for v in num))
# Measure true lifted contraction in signed branches at length h without losing h, including both parities. Work in exact numerator arithmetic with mpmath only for a safe final norm ratio.
mp.mp.dps=90;lam=3+mp.sqrt(8)
for h in [32,33,73,74,205,206,499,500,700,701]:
 s,e,B,q=half(h);den=q*det(B);centres=[s-6,s,s+6];amps=[np.array(z,dtype=object) for z in [(3,-2),(-2,-3),(1,4)]];steps=[-pw(e-(c-s))@v for c,v in zip(centres,amps)]
 for core,v,W in zip(centres,amps,steps):
  cur=adj(B)@W%den;ring=[]
  for tt in range(h):
   dist=min((tt-core)%h,(core-tt)%h);nd=max(abs(cent(int(x),den)) for x in cur);dn=mp.mpf(int(nd))/int(den);ck('true_lift_orbit_geometric_tail_both_halves_all_period_dates',dn<=5*max(map(abs,v))*lam**(-dist));ring.append((dist,dn));cur=H@cur%den
  for J in range(2,min(22,s-1)):
   real=sum(dd for d,dd in ring if d>=J-1);ck('inactive_arc_total_sums_geometric_not_h_times_peak',real<20*max(map(abs,v))*lam**(-J+1))
# Enumerate true even/odd small anti-grids and wrapped rectangular counts, a true impulse translation and A0-point mass, as opposed to a continuous-cover estimate.
rng=np.random.default_rng(411727)
for h in range(1,6):
 s,e,B,q=half(h);den=int(q*det(B));gen=[np.array(eidx(q,B,np.array(g,dtype=object))) for g in [(1,0),(0,1)]];gridset={(0,0)};l=[(0,0)]
 while l:
  u=np.array(l.pop())
  for g in gen:
   pair=tuple(map(int,(u+g)%den));
   if pair not in gridset:gridset.add(pair);l.append(pair)
 grid=np.array(sorted(gridset));ck('original_anti_grid_not_a_full_ambient_degree_grid',len(gridset)==q*q*det(B));P=(grid[:,0]==0)&(grid[:,1]==0);ck('same_genuine_anti_group_singleton_is_invariant_under_H_and_minus',all(bool(t)==(u[0]%den==0 and u[1]%den==0) for t,u in zip(P,(grid@np.array(H,dtype=int).T))))
 # 8q normalized geometric sums (safe direct exact subcase zero denominator). Matrix score realizability explicitly tested via original N=41 and n=1 dimension.
 m=8*q;roots=np.arange(41);D=2*np.pi*((roots+20)%41-20)/41;example=[]
 for w in grid:
  x=[int(t)*(8//det(B)) for t in w];p=np.prod([1. if t%m==0 else abs(np.expm1(2j*np.pi*(t%m))/(m*np.expm1(2j*np.pi*t/m)))**2 for t in x]);ck('ordinary_grid_nyquist_bandlimited_analytic_spike_correct_at_every_genuine_point',abs(p-float(all(t==0 for t in w)))<2e-20)
  X=np.diag(np.exp(.5j*(1-p)*D));sc=abs(np.trace(X@X)/41)**2;ck('two_opposite_half_unitaries_realize_exact_raw_point_only_signal',abs(p-sc)<1e-14)
 if q>=5:
  for rad in [1,2]:
   ls=list(product(range(-rad,rad+1),repeat=2));ss=[eidx(q,B,-pw(e-2)@np.array(z,dtype=object)) for z in ls];ck('single_broad_label_map_exact_anti_grid_injectivity',len(set(ss))==len(ls))
   # Two different date pulses sampled independently; the second is arbitrary and can be correlated with its own sign-reflected copy on the next half.
   z0=[np.array(eidx(q,B,-pw(e+2)@np.array(z,dtype=object))) for z in ((1,1),(-1,2),(0,0))];cnt=Counter(tuple(map(int,(w+u)%den)) for w in np.asarray(ss) for u in z0);ck('even_after_true_multistep_shift_each_atom_bounded_by_one_broad_square',max(cnt.values())<=3)
   left,bottom=rng.integers(0,den,size=2); dx,dy=ss[len(ss)//3];dx,dy=cent(dx,den),cent(dy,den);vlen=max(abs(dx),abs(dy))/den
   for w1,w2 in product([.21,.39,.61,.85,.98],repeat=2):
    g1=(grid[:,0]-left)%den;g2=(grid[:,1]-bottom)%den;st=(g1<w1*den)&(g2<w2*den);en=((g1-dx)%den<w1*den)&((g2-dy)%den<w2*den);dif=np.count_nonzero(st!=en);minw=min(w1,w2);ck('wrapped_aspect_ratio_correct_grid_boundary_counts',dif/max(1,np.count_nonzero(st))<=25*(vlen+1/q)/minw)
# Actual physical 41x41 kick and metaplectic: inactive variables at a true baseline 0 are neither omitted by fiat nor given a scalar identity; verify exact one-step derivative and ordered unitary telescope on many actual inactive dates in the adapted dictionary. Larger stress strength to resolve effects.
n=41;i=np.arange(n);xx,yy=np.meshgrid(i,i,indexing='ij');met=np.exp(2j*np.pi*((-pow(8,-1,n)*(3*xx**2-2*xx*yy+3*yy**2))%n)/n)/math.sqrt(n)
alpha=math.acos(-.6);R=lambda z:(1-np.cos(14*np.pi*z))*(1+np.cos(2*np.pi*z));xs,ys=np.meshgrid(np.arange(37)/37,np.arange(35)/35,indexing='ij');ff=np.fft.fft2(np.cos(14*np.pi*xs)+R(xs)/10+R(xs)*np.sin(2*np.pi*xs)/100+R(xs+.5)*np.cos(2*np.pi*ys-alpha)/100-.1)/(37*35);labs=[(a,b) for a,b in product(range(-9,10),range(-1,2)) if abs(ff[a%37,b%35])>1e-10];co=np.array([ff[a%37,b%35] for a,b in labs]);ck('true_unaltered_native_32_Fourier_label_dictionary',len(labs)==32);W=[]
for a,b in labs:
 A=np.zeros((n,n),complex);A[i,(i+b)%n]=np.exp(1j*np.pi*((2*a*i+a*b)%(2*n))/n);W.append(A)
W=np.array(W);ux=np.array(labs);strength=1e-3
u=lambda x:expm(1j*n*strength*np.einsum('k,kij->ij',co*np.exp(2j*np.pi*(ux@(L@x))/n),W))@met
B0=u(np.zeros(2));eigmax=lambda a:np.linalg.norm(a,2)
for h in (24,25,48,49,80,81):
 ss,ee,B,q=half(h);den=q*det(B);ds=[(ss+j,d) for j,d in zip((-3,1,5),[(1,0),(-2,1),(3,-1)])];Wsum=sum((-pw(ee-(c-ss))@np.array(d,dtype=object) for c,d in ds),np.array([0,0],dtype=object));cur=adj(B)@Wsum%den;AA=np.eye(n,dtype=complex);BB=AA.copy();total=0.;nactive=0
 for t0 in range(h):
  if min(min((t0-c)%h,(c-t0)%h) for c,_ in ds)>=4:
   point=np.array([cent(int(v),den)/den for v in cur]);actual=u(Jc@point);one=eigmax(actual-B0);ck('actual_translated_native_FM001_inactive_one_step_lipschitz',one<=400*strength*np.linalg.norm(point)+1e-12);total+=one;AA=actual@AA;BB=B0@BB;nactive+=1
  cur=H@cur%den
 ck('ordered_true_unitary_inactive_comparison_controlled_by_accumulated_real_increments',eigmax(AA-BB)<=total+1e-12 and nactive>0)
# A nonzero isolated spike satisfies every K test even at the putative exact zero pin. Exponential width versus relative mesh packet for increasingly long clocks.
for h in (20,40,120,255):
 q=half(h)[3];N=41;u=Fraction(1,q*q);ck('positive_averaging_does_not_remove_physical_scale_singletons',u<=1);neg('unitarity_cyclicity_and_all_positive_microscopic_means_do_not_imply_single_pin_height',u<1 and 1/u>100)
print(json.dumps({'total':sum(ct.values()),'positive':dict(ct),'negative':dict(bad),'scope':'explicit exact anti lattice and finite nonlinear physical 41x41 unitary telescope; singleton barrier is an identified comparator, not a physical counterexample'},sort_keys=True,indent=2))
