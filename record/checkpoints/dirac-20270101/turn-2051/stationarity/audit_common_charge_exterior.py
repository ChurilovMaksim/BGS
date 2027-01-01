if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import pathlib,hashlib,json,itertools,math
from collections import Counter
import numpy as np
p=pathlib.Path(__file__).parent
src=p/'../generic_signed/out/native_common_charge_exterior_joint_gap_transport_and_rank_stability.md'
H='9d857dfdc91c766ce2eadee6a12351182074f903b2f6cd811a6ca96b564f3e0e'
assert hashlib.sha256(src.read_bytes()).hexdigest()==H
rng=np.random.default_rng(5151);counts=Counter();errors={}
def eq(a,b,k,tol=2e-7):
 e=abs(a-b);assert e<=tol,(k,e);errors[k]=max(errors.get(k,0),e);counts[k]+=1
def unitary(n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def ht(a):return (a+a.conj().T)/2
def fn(a):return np.linalg.norm(a)**2
def rank(a):return np.linalg.matrix_rank(a,tol=1e-8)
def root(a):
 z,q=np.linalg.eigh(ht(a));assert z.min()>0
 return (q*np.sqrt(z))@q.conj().T
for k in range(2,10):
 for pp in range(1,k):
  # k−1 powers, largest assigned positive, last missing negative as exact sum
  ss=[-1]*(k-pp-1)+[1]*pp
  u=[3*ss[i]*4**i for i in range(k-1)];u+=[-sum(u)]
  assert sum(u)==0 and u[-1]<0
  for v in [u]+[[u[i]+(i==j)-(i==k-1) for i in range(k)] for j in range(k-1)]:
   sums=Counter(sum(v[i] for i in range(k) if mask>>i&1) for mask in range(2**k));assert sums[0]==2 and all(m==1 for s,m in sums.items() if s);counts['charge_subset_uniqueness']+=1
# Exact factorization and joint ratios from physical common exterior model.
for k in (2,3,4):
 for n in (2,3):
  u=[3*4**i for i in range(k-1)];u+=[-sum(u)]
  tuples=[t for t in itertools.product(range(n),repeat=k) if len(set(t))>1];d=len(tuples)
  for rep in range(4):
   phase=rng.uniform(-2,2,n);Q=unitary(d);S=unitary(d);X=Q@np.diag(rng.uniform(.25,.95,d))@S;F=X.conj().T@X
   AA=[];TT=[]
   for v in [u]+[[u[i]+(i==j)-(i==k-1) for i in range(k)] for j in range(k-1)]:
    z=np.exp(1j*np.array([sum(v[i]*phase[t[i]] for i in range(k)) for t in tuples]));W=np.diag(z)
    A=X.conj().T@(np.eye(d)-W)@X
    eq(fn(A+A.conj().T-X.conj().T@(np.eye(d)-W)@(np.eye(d)-W.conj().T)@X),0,'positive_common_factor')
    H1=A@np.linalg.solve(A+A.conj().T,A.conj().T);T=-np.linalg.solve(A,A.conj().T)
    eq(fn(H1-F),0,'metric_recovery');eq(fn(T-np.linalg.solve(X,W.conj().T@X)),0,'clock_cayley')
    AA.append(A);TT.append(T)
   RH=root(F);out=[]
   for j in range(k-1):
    V=RH@TT[0]@np.linalg.inv(TT[j+1])@np.linalg.inv(RH)
    e=np.exp(1j*np.array([phase[t[j]]-phase[t[-1]] for t in tuples]));U=X@np.linalg.inv(RH)
    eq(fn(V-U.conj().T@np.diag(e)@U),0,'joint_ratio_whitening');eq(fn(V.conj().T@V-np.eye(d)),0,'ratio_unitary');out.append(V)
   for i in range(k-1):
    for j in range(i):eq(fn(out[i]@out[j]-out[j]@out[i]),0,'joint_commutation')
# Direct partition multiplicity: all ordered tuples exactly one equality partition, no factorial factor.
def part(t):
 d={}
 for i,v in enumerate(t):d.setdefault(v,[]).append(i)
 return tuple(sorted(tuple(v) for v in d.values()))
for n in (2,3,4):
 for k in range(2,7):
  group={}
  for t in itertools.product(range(n),repeat=k):group.setdefault(part(t),[]).append(t)
  for pp,ts in group.items():
   b=len(pp);assert len(ts)==math.prod(range(n-b+1,n+1));counts['exact_target_partition_assignments']+=1
   # independently reconstruct by deterministic block order
   ts1=[]
   for labels in itertools.permutations(range(n),b):
    t=[None]*k
    for ll,block in zip(labels,pp):
     for j in block:t[j]=ll
    ts1.append(tuple(t))
   assert sorted(ts)==sorted(ts1);counts['raw_partition_reconstruction']+=1
# Möbius amplitudes check arbitrary nonnormal contractions, including rank perturbation.
def cc(D,N):
 b=(N-1)/(N+1);I=np.eye(len(D));return -(D-b*I)@np.linalg.inv(I-b*D)
def aa(D,N,r=.5,alpha=.7):
 K=cc(D,N);I=np.eye(len(D));return np.sqrt(1-r*r)/2*(I-K)@np.linalg.inv(I-r*np.exp(-1j*alpha)*K)
def gate(D,eps):
 I=np.eye(len(D));return (I-D)@np.linalg.inv(I-(1-eps)*D)
for n in (3,5,7):
 for rep in range(12):
  D=(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));D*=.95/np.linalg.norm(D,2)
  for N in (3,41,1681):
   b=(N-1)/(N+1);I=np.eye(n);K=cc(D,N);J=np.linalg.inv(I-b*D)
   eq(fn(I-K.conj().T@K-(1-b*b)*J.conj().T@(I-D.conj().T@D)@J),0,'operator_Mobius_contraction')
   assert np.linalg.norm(aa(D,N),2)<=np.sqrt(3)+1e-9;counts['uniform_sensor_bound']+=1
   E=D.copy();E[:,0]*=.8
   assert rank(D-E)==1 and rank(aa(D,N)-aa(E,N))<=1;counts['primitive_Mobius_rank']+=1
   for eps in (.3,.02,1e-7):
    assert np.linalg.norm(gate(D,eps),2)<=2+1e-8 and rank(gate(D,eps)-gate(E,eps))<=1;counts['uniform_gate_and_rank']+=1
   for theta in (-1.4,-.01,0,.7,1.9):
    z=np.exp(1j*theta);s=N/np.pi*np.tan(theta/2);c=(np.pi*s-1j)/(np.pi*s+1j)
    K1=cc(np.array([[z]]),N)[0,0];eq(abs(c-K1),0,'scalar_signed_compactification')
# Common metric surgery from two compatible models form-level compression; constants on rank-one variation checked exactly.
for n in (5,8):
 for k in (2,3,4):
  for rep in range(10):
   Hm=unitary(n)@np.diag(np.ones(n)) # overwrite nonpositive fixture
   R=unitary(n);Hm=R@np.diag(rng.uniform(.15,2,n))@R.conj().T;S=root(Hm)
   V=[unitary(n)@np.diag(np.exp(1j*rng.uniform(-2,2,n))) for _ in range(k-1)]
   L=[S@x@S for x in V];J=unitary(n)[:,:n-1];Hp=J.conj().T@Hm@J;Sp=root(Hp);I=np.linalg.inv(Sp);K=S@J@I
   eq(fn(K.conj().T@K-np.eye(n-1)),0,'metric_common_isometry')
   Vp=[I@J.conj().T@x@J@I for x in L]
   for a,b in zip(V,Vp):eq(fn(K.conj().T@a@K-b),0,'compressed_metric_operator')
   D=np.eye(n);Dp=np.eye(n-1)
   for a,b in zip(V,Vp):D=D@aa(a,41);Dp=Dp@aa(b,41)
   bound=(8*(k-1)+1)*3**(k-1)
   assert abs(fn(D)-fn(Dp))<=bound+1e-8;counts['uniform_raw_surgery_bound']+=1
for k in range(2,50):
 for rep in range(10):
  r=[int(x) for x in rng.integers(0,20,size=k)];h=4*r[0]+sum(6*r[0]+2*r[i] for i in range(1,k))+sum(8*r[0]+2*r[i]+2*r[j] for i in range(1,k) for j in range(i+1,k))
  assert h==(4*k*k-6*k+6)*r[0]+2*(k-1)*sum(r[1:]);counts['exact_all_pair_rank_budget']+=1
out={'status':'PASS','source':H,'counts':dict(counts),'max_errors':errors}
print(json.dumps(out,sort_keys=True));(p/'audit_common_charge_exterior.json').write_text(json.dumps(out,sort_keys=True)+'\n')
