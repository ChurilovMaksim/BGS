if not __debug__: raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
import itertools,math,pathlib,hashlib,json,numpy as np
from collections import Counter,defaultdict
from scipy.special import j0,jv
from scipy.linalg import block_diag
root=pathlib.Path(__file__).resolve().parents[1]
src={'palm':('frontier/unheated-palm/native_unheated_spectral_pinching_and_total_variation_palm_demarking.md','14c2b105c265282eca1e93575e6d5182093f43ea97a2c7f91e4f9ab626c09479'),'sharp_Egorov':('frontier/sharp-egorov/sharp_two_generator_egorov_at_the_planck_threshold_and_free_propagation.md','9911a50209b93f3bbf955c224d86039effef79eb3e7f18fc46271866e28056ca'),'w6':('signed_giant62/native_complete_net_charge_poisson_history_in_total_variation.md','6abe5f998712e5de5a18158d1284f127fcc8cc18573b92a16169a74d89c5e968')}
for k in list(src):
 f,h=src[k];assert hashlib.sha256((root/f).read_bytes()).hexdigest()==h;src[k]=h
cnt=Counter();neg=Counter();errs={};rng=np.random.default_rng(43361);tj=2j*np.pi
def ck(k,y):
 if not y:raise AssertionError(k)
 cnt[k]+=1
def err(k,x,tol=4e-9):
 errs[k]=max(errs.get(k,0),float(x));ck(k,x<tol)
def adv(k,y):
 if y:neg[k]+=1
# Full nonradical torus Fourier handling. A deliberate highly oscillatory bare reference chirp
# makes the incorrectly unstripped output starkly different. Matrix coefficients are
# complex and have the correct right/left composition order, not componentwise scalar products.
for n,m in ((5,7),(7,9),(11,6),(13,8),(17,9)):
 G=np.indices((n,m));size=n*m
 for z in range(7):
  chirp=np.exp(tj*(G[0]**2/n+G[1]**2/m));am=rng.normal(size=(n,m))+1j*rng.normal(size=(n,m));am/=np.linalg.norm(am)
  gam=np.fft.ifft2(am)*np.sqrt(size);beta=chirp*gam
  cov=np.array([[np.vdot(np.roll(beta*chirp.conj(),(-a,-b),(0,1)),beta*chirp.conj()) for b in range(m)] for a in range(n)])
  # measured quantities averaged FT sign convention, unitary transform on winding labels.
  err('unitary_vs_averaged_chirp_full_charge',np.max(abs(np.fft.ifft2(cov)-abs(am)**2)))
  adv('omitting_bare_chirp_changes_full_charge',np.linalg.norm((abs(np.fft.fft2(beta)/np.sqrt(size))**2-abs(am)**2).ravel(),1)>.25)
  # sparse Fourier algebra multiplication in genuinely noncommuting small complex matrices.
  f={};h={}
  for k in range(6):
   a=(int(rng.integers(n)),int(rng.integers(m)));f[a]=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
   a=(int(rng.integers(n)),int(rng.integers(m)));h[a]=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
  d=defaultdict(lambda:np.zeros((2,2),complex));wrong=defaultdict(lambda:np.zeros((2,2),complex))
  for (x,y),A in f.items():
   for (u,v),B in h.items():
    k=((x+u)%n,(y+v)%m);d[k]+=A@B;wrong[k]+=B@A
  for i,j in rng.integers(0,min(n,m),size=(12,2)):
   ev=lambda a:sum(B*np.exp(tj*(i*k[0]/n+j*k[1]/m)) for k,B in a.items())
   err('operator_full_fourier_algebra_not_scalar_max',np.linalg.norm(ev(f)@ev(h)-ev(d)))
   adv('wrong_order_operator_Wiener',np.linalg.norm(ev(f)@ev(h)-ev(wrong))>1.e-2)
  ck('traceideal_module_fourier_bound',sum(np.linalg.svd(a,compute_uv=False).sum() for a in d.values())<=sum(np.linalg.norm(a,2) for a in f.values())*sum(np.linalg.svd(a,compute_uv=False).sum() for a in h.values())+1.e-10)
  # Actual Poisson-net via independently updated convolution vs spectral characteristic over all G.
  mass=np.zeros((n,m));mass[0,0]=1;cf=np.ones((n,m),complex)
  for _ in range(6):
   k=(int(rng.integers(n)),int(rng.integers(m)));s=float(rng.uniform(.1,.45));out=np.zeros_like(mass)
   p=math.exp(-s)
   for l in range(23):
    out+=p*np.roll(mass,(k[0]*l,k[1]*l),(0,1));p*=s/(l+1)
   mass=out;cf*=np.exp(s*(np.exp(tj*(G[0]*k[0]/n+G[1]*k[1]/m))-1))
  err('independent_full_Poisson_chip_updates_vs_all_character_exponents',np.linalg.norm((np.fft.fft2(cf)/size-mass).ravel(),1))
# True degeneracy-resolved Palm normalization, with nuisance eigenbasis chosen by diagonalizing the *postselected* mark on each eigenspace
for ks in ((1,2,4,1),(3,2,3,4),(1,5,3,2,4)):
 n=sum(ks);t=np.repeat(rng.uniform(-np.pi,np.pi,len(ks)),ks);E=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));E=np.linalg.qr(E)[0]
 U=(E*np.exp(1j*t)[None,:])@E.conj().T
 for s in range(10):
  V=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
  r=int(rng.integers(1,n));M=V[:,:r]@V[:,:r].conj().T;M0=E.conj().T@M@E
  cuts=np.cumsum([0,*ks]);Pin=block_diag(*(M0[a:b,a:b] for a,b in zip(cuts[:-1],cuts[1:])))
  F=block_diag(*(np.linalg.eigh(M0[a:b,a:b])[1] for a,b in zip(cuts[:-1],cuts[1:])))
  weights=np.diag(F.conj().T@M0@F).real;p=r/n;poster=weights/r
  err('adaptive_worst_eigenbasis_completes_pinching_HS',abs(np.mean((weights-p)**2)-np.linalg.norm(Pin-p*np.eye(n))**2/n))
  path=E@F
  err('adaptive_basis_is_physical_even_with_degeneracy',np.linalg.norm(U@path-path*np.exp(1j*t)[None,:]))
  lhs=.5*abs(poster-1/n).sum();hat=(np.random.default_rng(s).choice(6,n),rng.random(n))
  groups=np.array(hat[0]);ndist=np.bincount(groups,weights=poster,minlength=6);unif=np.bincount(groups,minlength=6)/n
  ck('adversarial_postselected_label_Palm_pushforward',.5*abs(ndist-unif).sum()<=lhs+1.e-13 and lhs<=np.sqrt(np.mean((weights-p)**2))/p+1.e-13)
  adv('not_Haar_in_every_individual_state',np.max(abs(weights-p))>.04)
  # raw band is centered on genuine Q, not on powers. Build circuit observable depending on m, with group part removed.
  m=5+s;W=(E*np.exp(1j*m*t)[None,:])@E.conj().T;Y=M@W@M-W*(p*p);Y0=E.conj().T@Y@E;d0=t[:,None]-t[None,:]
  eta=.015;alphas=[t[0],*(d0.ravel()[::max(1,n//2)])];hp=abs(Y0)**2/n
  sup=max(np.sum(hp[abs(np.angle(np.exp(1j*(d0-a))))<=eta]) for a in alphas)
  for sec in range(1,6):
   K=4;rhs=(2/K)*hp.sum()
   for h in range(1,K):
    moved=E.conj().T@np.linalg.matrix_power(U,h*sec)@Y@np.linalg.matrix_power(U,-h*sec)@E
    tr=np.vdot(Y0,moved)/n
    err('physical_original_adjoint_lag_not_power_of_main_clock',abs(tr-np.sum(hp*np.exp(1j*h*sec*d0))))
    rhs+=(4/K**2)*(K-h)*abs(tr)
   ck('positive_auxiliary_kernel_inequality_all_adaptive_centers',sup<=rhs+1.e-11)
  adv('wrapped_Um_band_is_not_original_band',np.max(abs(np.exp(1j*m*d0)-np.exp(1j*d0)))>1)
# Exact group traces in Z² * C₂, with a centered field H symbol and TWO COMMUTING propagator coordinates.
def reduce(w):
 st=[]
 for x,y,z in w: # x=0: abelian pair y,z. x=1: field involution.
  if x:
   if st and st[-1][0]:st.pop()
   else:st.append((1,0,0))
  else:
   if st and not st[-1][0]:
    f,l,m=st.pop();y+=l;z+=m
   if y or z:st.append((0,y,z))
 return tuple(st)
def inv(w):return tuple((a,-b,-c) for a,b,c in w[::-1])
for k in range(400):
 word=tuple((1,0,0) if rng.random()<.54 else (0,int(rng.integers(-2,3)),0) for _ in range(int(rng.integers(1,13))))
 X=reduce(word);E=X if not any(a for a,b,c in X) else None
 for r in (-3,-1,1,2):
  T=1 if E is None and not reduce(inv(X)+((0,0,r),)+X+((0,0,-r),)) else 0
  ck('vertical_remote_group_coordinate_kills_full_centered_horizontal_word',T==0)
# Actual nonlinear shear Op(f_k) from its Fourier-Bessel series summed first in position, with genuine Weyl half-shift phases.
for n in (15,23,31,43,59,81,101):
 x=np.arange(n);eta=.075
 def B(k,l):
  mid=(x+l/2)/n
  out=np.zeros((n,n),complex);out[x,(x+l)%n]=np.exp(tj*(k*mid+l*eta*np.sin(2*np.pi*mid)))
  return out
 for j,jj in ((1,0),(-1,0),(0,1),(0,-1)):
  for k,l in rng.integers(-int(math.sqrt(n)),int(math.sqrt(n))+1,size=(24,2)):
   ph=np.exp(1j*np.pi*(jj*k-j*l)/n);z=B(j,jj)@B(k,l);b=B(j+k,jj+l)
   loss=np.linalg.norm(z-ph*b)/math.sqrt(n);bound=20*(1+abs(k)+abs(l))**2/n**2
   ck('nonlinear_symplectic_shear_asymmetric_Moyal_true_phase',loss<bound)
   adv('wrong_nonlinear_generator_phase_exceeds_correct_remainder',np.linalg.norm(z-ph.conj()*b)/math.sqrt(n)>max(3*loss,1e-6))
 for t in (.013,.043,-.055):
  u=int(math.sqrt(n));phi=lambda z:t*np.cos(2*np.pi*z*u/n);Z=np.exp(tj*phi(x))
  e=np.sqrt(np.mean(abs(np.roll(Z,-1)-Z)**2));lim=2*np.pi*math.sqrt(2)*np.pi*abs(t)
  ck('critical_generator_identity_Egorov_present_but_not_little_o',.45*lim<math.sqrt(n)*e<1.6*lim)
  for a,b in ((1,2),(u//2,u//2+1),(u-1,u//2+1)):
   for l in (-2,1,3):
    R=phi(x+b)-phi(x+a+b)-phi(x)+phi(x+a);value=np.mean(np.exp(tj*l*R))
    expected=j0(2*np.pi*l*4*abs(t*np.sin(np.pi*a*u/n)*np.sin(np.pi*b*u/n)))
    circ=n//math.gcd(n,u);cm=-t*(np.exp(tj*a*u/n)-1)*(np.exp(tj*b*u/n)-1)
    z=2*np.pi*l*abs(cm)
    grid=sum(1j**k*jv(k,z)*np.exp(1j*k*np.angle(cm)) for k in range(-60,61) if k%circ==0)
    err('critical_true_rectangle_with_all_finite_grid_aliases',abs(value-grid))
    if circ>=13:err('fine_grid_true_oscillatory_rectangle_vs_arcsine',abs(value-expected),.001)
    adv('coarse_identity_Egorov_not_yet_continuum_arcsine',abs(value-expected)>.00001)
    adv('one_finite_difference_is_not_the_Planck_rectangle',abs(value-np.mean(np.exp(tj*l*(phi(x+b)-phi(x)))))>.005)
if min(neg.values())<8 or len(neg)!=7:raise AssertionError(neg)
print(json.dumps({'status':'PASS','sources':src,'counts':cnt,'total':sum(cnt.values()),'negative':neg,'max_errors':errs,'scope':'Each section addresses a separate claim: full winding Wiener normalization, true pinching and two-clock Palm projector, actual nonlinear Weyl phase and threshold rectangle. Independent controls not empirical asymptotic proof.'},indent=2,sort_keys=True))
