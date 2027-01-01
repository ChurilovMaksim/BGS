import sys,math,json,itertools
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
import numpy as np
from scipy.linalg import expm,polar
from fractions import Fraction as F
rng=np.random.default_rng(413881);counts={};diag={}
def ck(n,b):counts[n]=counts.get(n,0)+1;assert bool(b),n
def md(n,v):diag[n]=max(float(v),diag.get(n,0))
def parts(n,m=None):
 if n==0:yield ()
 else:
  for i in range(min(n,m if m is not None else n),1-1,-1):
   for p in parts(n-i,i):yield (i,)+p

def hook(lam,t,kind):
 def row(i):return lam[i-1] if i<=len(lam) else 0
 def col(j):return sum(r>=j for r in lam)
 q=F(1);sh=[]
 for i,v in enumerate(lam,1):
  for j in range(1,v+1):
   h=v-j+col(j)-i+1
   if kind=='A':c=j-i
   elif kind=='C':c=i+j-col(i)-col(j)if i<=j else row(i)+row(j)+2-i-j
   else:c=i+j-col(i)-col(j)-2 if i<j else row(i)+row(j)-i-j
   q*=F(t+c,h);sh.append(c)
 return q,sh

def weyl(lam,l,kind):
 w=list(lam)+[0]*(l-len(lam));q=F(1)
 if kind=='B':rho=[F(2*(l-i)-1,2)for i in range(l)]
 elif kind=='C':rho=[F(l-i)for i in range(l)]
 else:rho=[F(l-i-1)for i in range(l)]
 for i in range(l):
  if kind!='D':q*=F(w[i]+rho[i],rho[i])
  for j in range(i+1,l):q*=F(w[i]-w[j]+rho[i]-rho[j],rho[i]-rho[j]);q*=F(w[i]+w[j]+rho[i]+rho[j],rho[i]+rho[j])
 return q
# Independent exact Weyl B,C,D and El-Samra–King stable tensor hook formulas, all partitions through weight 8.
ps=[p for n in range(1,9)for p in parts(n)]
for lam in ps:
 for l in (len(lam)+3,12,22):
  for kind in ('B','C','D'):
   t=2*l+(kind=='B');q,sh=hook(lam,t,kind);w=weyl(lam,l,kind);ck('exact_classical_Weyl_hook_all_parities',q==w and q.denominator==1);ck('distinct_small_shape_contents',sum(lam)==1 or len(set(sh))>=2)
   if sum(lam)>1:
    # Prime-power sieve exact explicit bound from two shifts and denominator of fixed rational leading constant.
    coeff=F(1)
    for i,x in enumerate(lam,1):
     for j in range(1,x+1):coeff/=x-j+sum(r>=j for r in lam)-i+1
    diff=abs(sh[0]-next(z for z in sh if z!=sh[0]));v=1
    while diff%41==0:diff//=41;v*=41
    bound=coeff.denominator*v+max(map(abs,sh));x=int(q);x0=x
    while x%41==0:x//=41
    ck('fixed_shift_prime_sieve_bound',x!=1 or t<=bound)
# Type A mixed Weyl formula direct highest weights with zero middle, exact rational product-correction.
def dimA(w):
 q=F(1)
 for i in range(len(w)):
  for j in range(i+1,len(w)):
   if w[i]!=w[j]:q*=F(w[i]-w[j]+j-i,j-i)
 return q
small=[p for n in range(1,5)for p in parts(n)]
for la in small:
 for mu in small:
  for t in (len(la)+len(mu)+2,19,53):
   w=list(la)+[0]*(t-len(la)-len(mu))+[-x for x in mu[::-1]];q=dimA(w);r=hook(la,t,'A')[0]*hook(mu,t,'A')[0];sh=[]
   for i,x in enumerate(la,1):
    for j,y in enumerate(mu,1):r*=F((t+1-i-j)*(t+x+y+1-i-j),(t+x+1-i-j)*(t+y+1-i-j));sh.append(x+y+1-i-j)
   ck('exact_mixed_A_cross_correction',q==r and q.denominator==1);ck('unique_unremoved_largest_shift',sh.count(max(sh))==1 and max(sh)==la[0]+mu[0]-1)
for l in (5,10,31,67,113,313):
 for j in range(1,l+1):
  p=math.comb(2*l,j);q=p-(math.comb(2*l,j-2)if j>=2 else 0);ck('primitive_symplectic_exterior_bound',q*(l+1)>=p)
# Exact no-additive-zero-fraction adverse control: p=.5 permits two independent sign-half variables with z=0.
A=np.diag([-.5,.5]);Y=np.kron(A,np.eye(2))+np.kron(np.eye(2),A);ck('large_zero_atom_ternary_fails_localization',np.array_equal(np.linalg.eigvalsh(Y),[-1,0,0,1]) and np.linalg.norm(Y-np.kron(A,np.eye(2)))**2/4==.25)
# Actual odd SO source ternary spectrum with p=1/41; perturb by arbitrary full-Hermitian site coupling.
def full_expect(Y,dims,site):
 n=math.prod(dims);order=[site]+[j for j in range(len(dims))if j!=site];perm=order+[len(dims)+j for j in order];D=dims[site];other=n//D;T=Y.reshape(tuple(dims)*2).transpose(perm).reshape(D,other,D,other);local=np.trace(T,axis1=1,axis2=3)/other;A=np.kron(local,np.eye(other)).reshape(tuple(dims[j]for j in order)*2).transpose(np.argsort(perm)).reshape(n,n);return local,A
for dims in ([41,2],[41,2,3]):
 n=math.prod(dims);Y0=np.kron(np.diag(np.r_[np.ones(20),0,-np.ones(20)]),np.eye(n//41));L=len(dims);ck('exact_odd_source_fraction',sum(np.linalg.eigvalsh(Y0)==0)*41==n)
 for rep in range(6):
  # A sparse coherent rank-two physical rotation with mixing across sites and true fixed spectrum.
  v=rng.normal(size=n)+1j*rng.normal(size=n);v/=np.linalg.norm(v);w=rng.normal(size=n)+1j*rng.normal(size=n);w-=v*np.vdot(v,w);w/=np.linalg.norm(w)
  for eps in (1e-6,1e-5,1e-3,.02):
   U=np.eye(n)+(np.cos(eps)-1)*(np.outer(v,v.conj())+np.outer(w,w.conj()))+np.sin(eps)*(np.outer(v,w.conj())-np.outer(w,v.conj()));Y=U@Y0@U.conj().T;B=[full_expect(Y,dims,j)[1]for j in range(L)];z=np.linalg.norm(Y-sum(B),'fro')**2/n;best=min(np.linalg.norm(Y-X,'fro')**2/n for X in B);ck('ternary_no_additive_1d_leakage',best<=16*L**3*z+1e-27);md('near_local_ternary_ratio',best/max(z,1e-30));ck('one_site_conditional_contractions',all(np.linalg.norm(X,2)<=1+1e-10 for X in B))
# Direct sparse skew-completeness and full complex product covariance against random complex T, incl d=41.
for d in (5,9,17,41):
 r=d*(d-1)//2;v=1-1/d;sc=np.sqrt(d/2);I=np.eye(d)
 for sample in range(6):
  T=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));T/=np.linalg.norm(T,'fro')/np.sqrt(d);s=np.zeros((d,d),complex);ms=0
  for i,j in itertools.combinations(range(d),2):
   Y=np.zeros((d,d),complex);Y[i,:]=1j*sc*T[j,:];Y[j,:]=-1j*sc*T[i,:];P=(Y-Y.T)/2;ms+=v/r*np.linalg.norm(P,'fro')**2/d
   B=np.zeros((d,d),complex);B[i,j]=1j*sc;B[j,i]=-1j*sc;s+=v/r*B@T@B
  truth=v*(np.trace(T)*I-T.T)/(d-1);ck('true_skew_completeness_complex_T',np.linalg.norm(s-truth,'fro')<1e-10)
  truth2=v/2*((d-2)/(d-1)*np.linalg.norm(T,'fro')**2/d+d/(d-1)*abs(np.trace(T)/d)**2);ck('normalized_skew_product_covariance_exact',abs(ms-truth2)<1e-10);ck('full_complex_product_covariance_floor',ms*v/r>=.15/d**2)
# DIRECT physical operator-Schmidt leakage and tensor polar product rounding in a small odd tensor chart.
def unit(n):q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));return q@np.diag(np.diag(r)/abs(np.diag(r)))
dims=[3,3,2];N=math.prod(dims);forbidden=False
for _ in range(12):
 g=unit(N);T=g.reshape(tuple(dims)*2).transpose(0,3,1,4,2,5).reshape(9,9,4)/np.sqrt(N);vs=[];loss=0
 for j,d in enumerate(dims[:2]):
  M=np.moveaxis(T,j,0).reshape(d*d,-1);q,s,rv=np.linalg.svd(M,full_matrices=False);vs.append(q[:,0]);loss+=1-s[0]**2;pur=np.sum(s**4);s0=0
  for a in range(d):
   for b in range(d):
    B=np.zeros((d,d),complex);B[a,b]=np.sqrt(d);A=np.kron(np.kron(B if j==0 else np.eye(3),B if j==1 else np.eye(3)),np.eye(2));Y=g@A@g.conj().T;loc,_=full_expect(Y,dims,j);s0+=np.linalg.norm(loc,'fro')**2/d
  ck('direct_partial_swap_purity_identity',abs(s0/(d*d)-pur)<1e-10)
 a,b=vs;rho=np.einsum('i,j,ijk->k',a.conj(),b.conj(),T);approx=np.einsum('i,j,k->ijk',a,b,rho);err=np.linalg.norm(T-approx)**2;ck('commuting_tensor_projection_union_loss',err<=loss+1e-10);A=a.reshape(3,3);B=b.reshape(3,3);C=rho.reshape(2,2);P=np.kron(np.kron(polar(A)[0],polar(B)[0]),polar(C)[0]);ck('physical_product_polar_round_bound',np.linalg.norm(g-P,'fro')**2/N<=4*err+1e-10)
print(json.dumps({'status':'PASS','total':sum(counts.values()),'counts':counts,'diagnostics':diag,'scope':'Independent exact Weyl identities, finite ternary and physical tensor stress; true native lower bound is analytic.'},sort_keys=True,indent=2))
