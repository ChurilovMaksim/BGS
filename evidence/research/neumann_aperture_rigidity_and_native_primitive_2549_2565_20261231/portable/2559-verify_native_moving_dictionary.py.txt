"""Finite exact-structure replay, adverse cases and checked-scope numerical tests. No finite-to-asymptotic fit."""
if not __debug__: raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
import numpy as np,itertools,math,json,hashlib,pathlib
from scipy.linalg import expm
base=pathlib.Path(__file__).resolve().parent
proof_name='native_all_rank_broad_core_plus_polynomial_moving_weyl_dictionary_escape.md'
required_sha='555649711bffb1d21032e30e518a5e339a2c20d158805dbf362f9a3749240cc6'
paths=[base/proof_name,base.parent.parent/'mathematics'/'fixed-map'/proof_name]
present=[p for p in paths if p.is_file()]
if not present: raise RuntimeError('missing exact proof source: '+proof_name)
if any(hashlib.sha256(p.read_bytes()).hexdigest()!=required_sha for p in present): raise RuntimeError('source drift')
src=present[0];sha=required_sha
rng=np.random.default_rng(3494472);c={};ne={};er={}
def ck(s,y):
 if not y:raise AssertionError(s)
 c[s]=c.get(s,0)+1
def err(s,v):
 er[s]=max(er.get(s,0),float(v));ck(s,v<3e-9)
def bad(s,y):
 if y:ne[s]=ne.get(s,0)+1
A=lambda x:x.conj().T
unit=lambda n:np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def W(n,x):
 u,l=x;j=np.arange(n);v=np.zeros((n,n),complex);v[j,(j+l)%n]=np.exp(2j*np.pi*u*(j+l/2)/n);return v
def bare(n):
 j=np.arange(n);f=np.exp(2j*np.pi*j[:,None]*j[None,:]/n)/np.sqrt(n);d=np.diag(np.exp(2j*np.pi*j*j/n));a=f@d@A(f);return f@f@a@d@a
def ham(n):
 r={0:1,1:.5,-1:.5,7:-.5,-7:-.5,6:-.25,-6:-.25,8:-.25,-8:-.25};f=lambda k:r.get(k,0)
 h=np.zeros((n,n),complex)
 for k in range(-9,10):
  h+=((abs(k)==7)/2+f(k)/10-(k==0)/10-1j*(f(k-1)-f(k+1))/200)*W(n,(k,0))
  for l in (-1,1):h+=((-1)**k)*f(k)*(-3-4j*l)/1000*W(n,(k,l))
 return h
for n in (3,5,7,9,13):
 j=np.arange(n);g=sum(np.exp(-np.pi*(j+z*n)**2/n) for z in range(-6,7));g/=np.linalg.norm(g);ks=list(itertools.product(range(n),repeat=2));w=np.asarray([W(n,k) for k in ks])
 G=(w@g).T;I=np.eye(n);err('normalized_discrete_frame',np.linalg.norm(G@A(G)/n-I))
 B=bare(n);op=ham(n);err('corrected_literal_symbol_Hermitian',np.linalg.norm(op-A(op)))
 for t in (0.,1e-80,.013):
  U=expm(1j*n*t*op)@B
  for h in (1,2,4,7):
   V=np.linalg.matrix_power(U,h); Vg=V@G
   L=np.einsum('aij,bij->ab',w.conj(),V@w@A(V))/n
   err('Weyl_columns_orthonormal',np.linalg.norm(A(L)@L-np.eye(n*n)))
   for _ in range(19):
    a,b=rng.integers(0,n*n,2);CW=w[a]@Vg;DW=V@w[b]@G
    err('exact_one_frame_complex_trace',abs(np.vdot(CW,DW)/(n*n)-L[a,b]))
    LC=A(G)@CW;LD=A(G)@DW
    err('exact_double_frame_chord_identity',abs(np.vdot(LC,LD)/n**3-L[a,b]))
    ck('double_frame_absolute_envelope',np.sum(abs(LC*LD))/n**3+2e-10>=abs(L[a,b]))
    bad('opposite_Weyl_star_is_wrong',abs(np.vdot(w[a].conj().T@Vg,DW)/(n*n)-L[a,b])>.02)
   if t in (0.,1e-80):
    vals=np.hypot(*np.array([(min(a,n-a),min(b,n-b)) for a,b in ks]).T)>n**.55
    bad('bare_fixed_chord_rate_false_and_native_finite_precrossover_nearly_permutation',np.any(vals) and np.max(np.abs(L[:,vals]))>.999999)
   if t==.013:bad('nonlinear_visible_high_columns_not_singleton',np.sum((abs(L[:,1:])>.01))>2*(n*n-1))
for n in (5,9,13,31,43):
 for s,t in ((-.477,.491),(.211,-.157),(.004,.003)):
  z=(np.arange(n)+.5)/n;x=z+s;y=z+t
  ga=lambda v:sum(np.exp(-n*(v+k)**2) for k in range(-5,6))
  # exact split by the relative image and completion of squares before any asymptotic
  c1=sum(ga(x)*ga(y))/np.sqrt(n)
  c2=sum(np.exp(-n*(s-t+b)**2/2)*sum(np.exp(-2*n*(z+(s+t+b)/2+k)**2) for k in range(-6,7)).sum() for b in range(-10,11))/np.sqrt(n)
  err('periodized_center_difference_complete_square',abs(c1-c2))
# Target-shift invariance of the elementary finite-jet slice sublevel ingredient; exact divided differences for real polynomials.
for k in range(1,8):
 for it in range(90):
  z=np.sort(rng.uniform(-1,1,k+1))
  if np.min(np.diff(z))<.035:continue
  p=rng.normal(size=k+1);p[0]+=rng.uniform(-20,20);y=np.polynomial.polynomial.polyval(z,p)
  coeff=np.array([1/np.prod(z[i]-np.delete(z,i)) for i in range(k+1)])
  err('divided_difference_removes_arbitrary_target',abs(sum(coeff*y)-p[-1]))
  ck('rate_power_from_separated_sublevel_points',abs(p[-1])<=max(abs(y))*sum(abs(coeff))+1e-9)
for d,r in ((3,2),(4,2),(3,3),(4,3)):
 V0=np.eye(d,dtype=complex);V0[1:,1:]=unit(d-1)
 V=V0
 for _ in range(r-1):V=np.kron(V,V0)
 ks=np.array(list(itertools.product(range(d),repeat=r)));p=d**r;ii=np.eye(p)
 for R in (0,1):
  core=np.all(ks<=R,axis=1);hd=np.flatnonzero(~core)
  for t0 in (-8,-1,0,9):
   for H in (2,3,5):
    L=2*H+1;total=np.zeros((p,p),complex);cor=np.zeros_like(total)
    full=np.zeros_like(total);errors=[];first=None
    for g0 in range(0,L,H):
     cols=[];arr=[]
     for j in range(g0,min(g0+H,L)):
      jx=t0+j;power=np.linalg.matrix_power(V,jx);cnt=1+(j%min(5,len(hd)));idx=np.sort(rng.choice(hd,cnt,replace=False));arr.append((j,idx));C=A(power)[:,idx];cols.append(C)
      if first is None:first=unit(p)[:,0]
      # Include low dictionary elements arbitrarily: erasing only high difference means no duplicate core cost
      S=np.zeros(p);S[idx]=1;S[np.flatnonzero(core)[0]]=1;mask=np.logical_or(core,S.astype(bool))
      cor+=A(power)@np.diag(~core)@power;total+=A(power)@np.diag(~mask)@power;full+=C@A(C)
     eps=0;z=0
     for i,(ji,idx) in enumerate(arr):
      for l in range(i+1,len(arr)):
       jl,idl=arr[l];block=np.linalg.matrix_power(V,jl-ji)[np.ix_(idl,idx)];direct=A(cols[l])@cols[i]
       err('reversed_two_dates_exact_gram',np.linalg.norm(block-direct))
       mx=max(abs(np.linalg.matrix_power(V0,jl-ji)[:,R+1:]).ravel());upper=mx*np.sqrt(len(idl)*len(idx))
       ck('high_source_tensor_entry_times_cardinality',np.linalg.norm(block,2)<=upper+1e-10)
       eps=max(eps,np.linalg.norm(block,2))
     X=np.concatenate(cols,axis=1);ck('arbitrary_moving_ragged_Gram_bound',np.linalg.norm(X,2)**2<=1+(len(cols)-1)*eps+1e-10)
     errors.append(1+(len(cols)-1)*eps)
    err('entire_core_disjoint_outlier_subtraction',np.linalg.norm(cor-total-full))
    ck('subblock_sum_unmeasured_all_rank',np.linalg.eigvalsh(full)[-1]<=sum(errors)+1e-9)
    err('scalar_permutation_exception',np.linalg.norm(total[:,0])+np.linalg.norm(full[:,0]))
    low=np.diag(np.arange(d)>R).astype(complex);one=np.eye(d)
    m=np.zeros((p,p),complex)
    for i in range(r):
     x=np.array([[1]])
     for k in range(r):x=np.kron(x,low if k==i else one)
     m+=x
    ck('tensor_core_marginal_full_positivity',min(np.linalg.eigvalsh(np.diag(~core)-m/r))>=-1e-10)
    bad('exclusive_projection_and_rank_zero_wrong',len(hd)>1 and r>1 and np.any((ks>R).sum(1)>1))
# Persistent scalar and bare moving-orbit obstructions prove why nonlinear high-chord input is necessary.
for n in (7,11,23,41,97):
 for j in range(1,15):
  x=np.array([j%n,(2*j+1)%n]);L=np.array([[3,2],[4,3]]);same=0
  for h in range(23):
   y=L@x%n;same+=1;x=y
  bad('arbitrarily_moving_singletons_capture_bare_orbits',same==23)
if len(ne)!=5 or min(ne.values())<5:raise AssertionError(ne)
print(json.dumps({'status':'PASS','signed_source':sha,'counts':c,'total':sum(c.values()),'maximum_absolute_errors':er,'negative':ne,'scope':'checked finite Weyl/frame/chord/Gram/coordinate inputs; actual literal coupling is below ordinary precision at these dimensions; auxiliary visible coupling not evidence for the asymptotic'},sort_keys=True,indent=2))
