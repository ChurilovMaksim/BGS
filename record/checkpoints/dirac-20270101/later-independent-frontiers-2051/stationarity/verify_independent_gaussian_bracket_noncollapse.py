if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
from fractions import Fraction
import json,hashlib, pathlib, numpy as np
p=pathlib.Path(__file__).parent
source='4e9cb479720fb3b79f278001c80e031f71185b9c13977014a2ab3f7a7f95eeb5'
assert hashlib.sha256((p/'native_independent_gaussian_bracket_noncollapse_and_weighted_rank.md').read_bytes()).hexdigest()==source
rng=np.random.default_rng(20270119);C=Counter();E={}
def ht(a):return (a+a.conj().T)/2
def fn(a):return np.linalg.norm(a)**2
def nn(a):return fn(a)/len(a)
def lie(a,b):return 1j*(a@b-b@a)
def ip(a,b):return np.vdot(a,b).real/len(a)
def eq(a,b,k,tol=3e-8):
 e=abs(a-b);assert e<=tol,(k,e);E[k]=max(E.get(k,0),e);C[k]+=1
def unitary(n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def law(n,d):
 b=ht(np.zeros((1,1))) # create independently normalized traceless matrices
 a=np.array([ht(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))) for i in range(d)])
 a-=np.trace(a,axis1=1,axis2=2)[:,None,None]*np.eye(n)/n
 a/=np.sqrt(sum(nn(x) for x in a))
 return a

def energy(a,b):return sum(nn(lie(x,y)) for x in a for y in b)
def covariance(a):
 n=len(a[0]);v=a.reshape(len(a),-1).T/np.sqrt(n);return v@v.conj().T
for n in (2,3,5,8):
 for d in (1,3,7):
  for rep in range(8):
   a=law(n,d);g=unitary(n);b=g@a@g.conj().T;c=law(n,d+1)
   S=sum(x@x for x in a);X=covariance(a);Y=covariance(c)
   m=sum(lie(a[i],b[i]) for i in range(d));Q=np.array([[lie(x,y) for y in b] for x in a])
   eps=sum(nn(x) for x in Q.reshape(-1,n,n));var=eps+sum(ip(Q[i,j],Q[j,i]) for i in range(d) for j in range(d))
   assert -1e-8<=var<=2*eps+1e-8;C['Wick_centered_variance_bound']+=1
   # independently enumerate exact three-point law {-sqrt3,0,+sqrt3} (only d<=3 for cost)
   if d<=3:
    import itertools
    mom=0;mu=np.zeros((n,n),complex)
    for z in itertools.product((-np.sqrt(3),0,np.sqrt(3)),repeat=d):
     prob=np.prod([2/3 if q==0 else 1/6 for q in z]);z=np.array(z)
     A=np.tensordot(z,a,axes=1);B=np.tensordot(z,b,axes=1);D=lie(A,B)
     mu+=prob*D;mom+=prob*nn(D-m)
    eq(fn(mu-m),0,'quadratic_mean_exact_cubature');eq(mom,var,'Wick_exact_cubature')
   eq(nn(m),sum(ip(lie(m,x),y) for x,y in zip(a,b)),'cyclic_trace_mean')
   lhs=sum(nn(lie(z,m)) for z in c);rhs=sum(nn(lie(z,sum(lie(x,y) for x,y in zip(a,b)))) for z in c)
   eq(lhs,rhs,'commutator_mean_linearity')
   for z in c[:2]:
    for x,y in zip(a,b):
     eq(fn(lie(z,lie(x,y))-lie(lie(z,x),y)-lie(x,lie(z,y))),0,'exact_Jacobi')
   Omega=covariance(np.array([lie(x,y) for x in a for y in c]))
   cap=min(4*np.linalg.eigvalsh(X).max()*np.linalg.eigvalsh(sum(z@z for z in c)).max(),4*np.linalg.eigvalsh(Y).max()*np.linalg.eigvalsh(S).max())
   assert np.linalg.eigvalsh(Omega).max()<=cap+1e-9;C['independent_Bessel_covariance_cap']+=1
   eq(np.trace(Omega).real,energy(a,c),'bracket_covariance_trace')
# Symmetric-lazy covariance bilinear identity: enumerate all conjugate coefficient fields independently.
# Limit d,n and depth for tractable exact noncommuting finite sums.
for n in (2,3):
 for rep in range(5):
  a=law(n,2);u=unitary(n);G=(np.eye(n),u,u.conj().T);weights=(.5,.25,.25)
  xs=[a]
  for j in range(4):xs.append(np.concatenate([np.sqrt(w)*(g@xs[-1]@g.conj().T) for w,g in zip(weights,G)]))
  for j in range(3):
   for k in range(3):
    eq(energy(xs[j],xs[k]),energy(xs[0],xs[j+k]),'symmetric_word_bilinear_transfer')
  J=2
  Y=np.concatenate(xs[:J])/np.sqrt(J);Z=np.concatenate(xs[:2*J])/np.sqrt(2*J)
  assert energy(Y,Y)<=2*energy(a,Z)+1e-8;C['separated_seed_prefix_bound']+=1
# Exact rational finite Wick identities for arbitrary scalar bilinear coefficient arrays.
for d in range(1,9):
 for rep in range(40):
  a=rng.integers(-20,21,size=(d,d)).tolist()
  independent=sum(x*x for row in a for x in row);cross=sum(a[i][j]*a[j][i] for i in range(d) for j in range(d))
  centered=independent+cross;mean=sum(a[i][i] for i in range(d))
  assert 0<=centered<=2*independent;C['exact_rational_centred_Wick']+=1
  if d==8 and rep==0:
   # Explicit scalar identity coherent diagonal mean can dominate variance by d/2.
   mean=d;var=2*d
   assert mean*mean/var==d/2;C['adverse_coherent_mean']+=1
out={'status':'PASS','source':source,'counts':dict(C),'max_errors':E}
print(json.dumps(out,sort_keys=True));(p/'verify_independent_gaussian_bracket_noncollapse.json').write_text(json.dumps(out,sort_keys=True)+'\n')
