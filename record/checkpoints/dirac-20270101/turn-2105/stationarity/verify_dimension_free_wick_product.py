if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
import numpy as np
import pathlib,hashlib,json,itertools
p=pathlib.Path(__file__).parent
source='f72426599e33220f843deee54be28b7a6c790b5f6f8c0102d2768ead9d5a44fb'
assert hashlib.sha256((p/'native_dimension_free_wick_product_and_deeper_lie_covariance.md').read_bytes()).hexdigest()==source
rng=np.random.default_rng(20270101);C=Counter();E={}
def fn(a):return np.linalg.norm(a)**2
def ht(a):return (a+a.conj().T)/2
def eq(a,b,k,tol=3e-8):
 e=abs(a-b);assert e<=tol,(k,e);E[k]=max(E.get(k,0),e);C[k]+=1
def variance(A):return max(np.linalg.eigvalsh(sum(a@a.conj().T for a in A)).max(),np.linalg.eigvalsh(sum(a.conj().T@a for a in A)).max())
for m,n,r in ((3,2,4),(5,5,3),(7,4,2),(2,8,7)):
 for d in (1,2,3,7):
  for rep in range(10):
   A=rng.normal(size=(d,m,n))+1j*rng.normal(size=(d,m,n));T=rng.normal(size=(d,n,r))+1j*rng.normal(size=(d,n,r));v=variance(A)
   Q=np.array([[a@t for t in T] for a in A]);first=sum(fn(x) for x in Q.reshape(-1,m,r));cross=sum(np.vdot(Q[i,j],Q[j,i]).real for i in range(d) for j in range(d));mean=sum(Q[i,i] for i in range(d));coherent=fn(mean)
   assert first<=v*sum(fn(t) for t in T)+1e-8;C['column_variance_first_Wick']+=1
   assert coherent<=v*sum(fn(t) for t in T)+1e-8;C['row_block_coherent_mean']+=1
   assert abs(cross)<=first+1e-8;C['cross_Wick_bound']+=1
   total=first+cross+coherent;assert total<=3*v*sum(fn(t) for t in T)+1e-8;C['dimension_free_product']+=1
   if d<=3:
    mom=0
    for z in itertools.product((-np.sqrt(3),0,np.sqrt(3)),repeat=d):
     prob=np.prod([2/3 if q==0 else 1/6 for q in z]);z=np.array(z);a=np.tensordot(z,A,axes=1);t=np.tensordot(z,T,axes=1)
     mom+=prob*fn(a@t)
    eq(mom,total,'exact_3point_Gaussian_Wick')
   # right product bound through adjoint
   Q2=np.array([[t.conj().T@a.conj().T for a in A] for t in T]);first2=sum(fn(x) for x in Q2.reshape(-1,r,m));cross2=sum(np.vdot(Q2[i,j],Q2[j,i]).real for i in range(d) for j in range(d));coherent2=fn(sum(Q2[i,i] for i in range(d)))
   eq(first2+cross2+coherent2,total,'right_product_adjoint')
# Independent mixed representation Ward estimate via exact coefficient expansions: no op maximum.
for n in (2,3):
 for rep in range(10):
  d=3;A=np.array([ht(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))) for _ in range(d)]);A-=np.trace(A,axis1=1,axis2=2)[:,None,None]*np.eye(n)/n
  A/=np.sqrt(variance(A));I=np.eye(n)
  def J(a):
   out=np.zeros((n**4,n**4),complex)
   for k in range(4):
    arr=[I]*4;arr[k]=a if k<2 else -a.conj();out+=np.kron(np.kron(arr[0],arr[1]),np.kron(arr[2],arr[3]))
   return out
  B=[J(a) for a in A];S=sum(x@x for x in B)
  assert np.linalg.eigvalsh(S).max()<=16+1e-7;C['collective_generator_variance']+=1
  psi=rng.normal(size=n**4)+1j*rng.normal(size=n**4);psi/=np.linalg.norm(psi)
  v=sum(fn(x@psi) for x in B);p1=sum(fn(x@y@psi) for x in B for y in B)
  assert p1<=16*v+1e-8;C['independent_collective_Ward_product']+=1
  bracket=sum(fn((x@y-y@x)@psi) for x in B for y in B)
  assert bracket<=64*v+1e-8;C['dimension_free_indep_Ward_bracket']+=1
# Exact rational recurrence depth loss arithmetic with integer-safe margins.
from fractions import Fraction as F
beta=F(1,8);gain=F(1,100)
assert beta-gain==F(23,200) and beta-2*gain==F(21,200);C['exact_improved_exponent_margins']+=1
out={'status':'PASS','source':source,'counts':dict(C),'max_errors':E}
print(json.dumps(out,sort_keys=True));(p/'verify_dimension_free_wick_product.json').write_text(json.dumps(out,sort_keys=True)+'\n')
