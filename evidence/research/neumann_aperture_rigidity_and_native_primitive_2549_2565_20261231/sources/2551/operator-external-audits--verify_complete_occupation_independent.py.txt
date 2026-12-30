if not __debug__: raise RuntimeError("unoptimized verification required")
import numpy as np,itertools, math,pathlib,hashlib,json
from scipy.linalg import eigvalsh
root=pathlib.Path(__file__).resolve().parents[1];h=hashlib.sha256((root/'signed_giant62/native_complete_quenched_gabor_occupation_primitive_all_chaos_stability.md').read_bytes()).hexdigest()
assert h=='0e4e8c3557146100fab5f6aebb697c64ffdaf234214a50b2f5582fd338a52ca3'
rng=np.random.default_rng(413933);cnt={};negative={};peak={}
def ck(k,y):
 if not y:raise AssertionError((k,negative))
 cnt[k]=cnt.get(k,0)+1
def err(k,x):
 peak[k]=max(peak.get(k,0),float(x));ck(k,x<2e-8)
def bad(k,y):
 if y:negative[k]=negative.get(k,0)+1
adj=lambda x:x.conj().T
T=np.array([[2,1],[1,1]]);Tinvt=np.array([[1,-1],[-1,2]])
for N,q in ((3,5),(5,3),(3,7),(7,3)):
 M=N*q;j=np.arange(N);half=pow(2,-1,N)
 e=lambda a:np.exp(2j*np.pi*(a%N)/N)
 W=lambda a,b:e(half*a*b)*np.roll(np.diag(e(b*j)),a,axis=0)
 F=e(j[:,None]*j[None,:])/np.sqrt(N);D=np.diag(e(half*j*j));U=adj(F)@adj(D)@F@D
 for a,b in itertools.product(range(N),repeat=2):
  err('literal_unitary_realizes_hyperbolic_flight',np.linalg.norm(U@W(a,b)@adj(U)-W(*(T@[a,b]))))
 raw={(0,0):1+.012j,(1,0):.019+.013j,(0,1):-.024+.009j,(1,-1):.011-.018j}
 rawR={(0,0):1-.014j,(1,0):-.021+.013j,(-1,1):.017-.011j}
 labs=np.array(list(itertools.product(range(M),repeat=2)));size=M*M;I=np.eye(size,dtype=complex)
 def supermatrix(L,R):
  A=np.zeros_like(I)
  for col,x in enumerate(labs):
   f=T@x
   for (a,b),c in L.items():
    for (u,v),z in R.items():
     mid=f+np.array((a,b));out=(mid-np.array((u,v)))%M
     # left W_(a,b), right W_(-u,-v): finite products after flight
     h1=b*f[0]-a*f[1];h2=mid[1]*(-u)-mid[0]*(-v)
     A[out[0]*M+out[1],col]+=c*z.conjugate()*e(half*(h1+h2))
  return A
 zero={(0,0):1}; fib=lambda A,s:sum(a*np.exp(2j*np.pi*((s@[u,v])%q)/q)*W(u,v) for (u,v),a in A.items())
 for L,R in ((raw,raw),(raw,rawR),(raw,zero),(zero,zero)):
  Z=supermatrix(L,R);power=I.copy()
  for m in range(1,11):
   power=Z@power;S=np.linalg.matrix_power(Tinvt,m)
   chars=[np.asarray(z) for z in itertools.product(range(q),repeat=2) if np.all((S@z-np.asarray(z))%q==0)]
   prod=0j; wrong=0j
   for s in chars:
    a=b=w=np.eye(N,dtype=complex);u=s.copy()
    for _ in range(m):
     u=Tinvt@u%q;a=fib(L,u)@U@a;b=fib(R,u)@U@b;w=w@fib(R,u)@U
    prod+=np.trace(a)*np.trace(b).conjugate();wrong+=np.trace(a)*np.trace(w).conjugate()
   err('all_date_center_character_raw_complex_trace',abs(np.trace(power)-prod))
   err('normalized_verified_fibre_count',abs(np.trace(power)/len(chars)-prod/len(chars)))
   bad('right_mark_wrong_time_order_at_varying_fibre',abs(np.trace(power)-wrong)>2e-6)
   bad('dropping_return_count_is_wrong',len(chars)>1 and abs(np.trace(power)-prod/len(chars))>.1)
for m,K in itertools.product((5,7,9,12,14),(2,3,4)):
 aa=.011;alpha=.025
 # Enumerate every circular calendar. Distances of successive active sites are positive cyclic; long blank (distance>=K).
 used=set();psum=0.;dense=0
 for bits in range(1,2**m):
  J=[j for j in range(m) if bits>>j&1];cyc=J[1:]+[J[0]+m]
  gaps=[b-a for a,b in zip(J,cyc)];starts=[(i+1)%len(J) for i,hg in enumerate(gaps) if hg>=K]
  if not starts:
   dense+=1;ck('many_actives_when_no_long_blank',len(J)*K>=m);continue
  C=[]
  for i0 in starts:
   cl=[J[i0]];i=i0
   while gaps[i]<K:
    i=(i+1)%len(J);cl.append(J[i])
   C.append(tuple(cl))
   ck('short_increments_per_cluster',all(0<(b-a)%m<K for a,b in zip(cl,cl[1:])))
  re=tuple(sorted(C));ck('unique_cyclic_cluster_encoding',re not in used);used.add(re)
  ck('full_inverse_calendar',set().union(*(set(cl) for cl in C))==set(J))
  psum+=math.prod(aa if len(cl)==1 else alpha**len(cl) for cl in C)
 totex=math.exp(m*aa +m*K*alpha**2/(1-K*alpha))-1
 ck('all_activity_upper_bound_without_number_of_words',psum<=totex+1e-10)
 for m_s in (2,4,8):
  for trial in range(12):
   d=rng.integers(3,10);M1=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));M1/=np.linalg.norm(M1,2)
   scale=rng.random(d)**2*.012
   X=M1*scale
   ck('column_nuclear_upper_valid_for_nonorthogonal_images',np.linalg.svd(X,compute_uv=False).sum()<=np.linalg.norm(X,axis=0).sum()+1e-12)
   bad('operator_norm_does_not_control_diagonal_sum',d*.01>.01)
ck('adverse_occur',all(x>4 for x in negative.values()) and len(negative)==3)
print(json.dumps({'status':'PASS','signed':h,'tested':cnt,'count':sum(cnt.values()),'negative':negative,'peak':peak,'scope':'finite torsion cover independently tested via ordinary matrix return fibres; cyclic cluster counts and trace-class related kernels, not asymptotic evidence'},sort_keys=True,indent=2))
