import numpy as np,itertools,math,json
from collections import defaultdict
rng=np.random.default_rng(20261231);checks=defaultdict(int);errs=defaultdict(float)
def chk(key,e,tol=3e-10):
 e=float(abs(e));checks[key]+=1;errs[key]=max(errs[key],e)
 if e>tol:raise AssertionError((key,e,tol))
def uni(n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
for n in (2,3,4):
 for q in (2,3):
  U=uni(n); eps=.007;pert=[rng.normal(size=n) for _ in range(q)];mu=np.mean(pert,axis=0);B=[uni(n) for _ in range(q)]
  # near-tight exact partition via same random conjugating basis
  W=uni(n);B=[W@np.diag((1+eps*(p-mu))/q)@W.conj().T for p in pert];eta=max(np.linalg.norm(q*b-np.eye(n),2) for b in B);chk('tightness',np.linalg.norm(sum(B)-np.eye(n)))
  for m in range(1,7):
   # arbitrary time calendar; macro stride list is arbitrary as well
   ts=rng.integers(-20,21,size=m); js=rng.integers(1,4,size=m);p=np.trace(np.linalg.matrix_power(U,int(sum(js))))
   calendars=[]
   for t in ts:
    Wt=np.linalg.matrix_power(U,int(t));calendars.append([Wt.conj().T@b@Wt for b in B]);chk('calendar_tightness',np.linalg.norm(sum(calendars[-1])-np.eye(n)))
   diff=0.;grouped=0j
   for cs in itertools.product(range(q),repeat=m):
    mat=np.eye(n,dtype=complex)
    for i,c in enumerate(cs): mat=np.linalg.matrix_power(U,int(js[i]))@calendars[i][c]@mat
    val=np.trace(mat);grouped+=val;err=abs(val-q**(-m)*p);assert err<=q**(-m)*n*((1+eta)**m-1)+1e-10;diff+=err;checks['per_word_bound']+=1
   chk('calendar_word_sum',grouped-p);assert diff<=n*((1+eta)**m-1)+1e-10;checks['full_word_TV_bound']+=1
# finite multiset convolution exponential, with two trace-word generators: exact norm error bound
from fractions import Fraction as F
for scale in (1,2,7):
 L={(1,0):F(3,10), (0,1):F(-2,7)};D={(1,0):F(1,1000*scale),(0,1):F(-1,500*scale)}
 def convolve(a,b,cap):
  out=defaultdict(F)
  for (i,j),x in a.items():
   for (k,l),y in b.items():
    if i+j+k+l<=cap:out[i+k,j+l]+=x*y
  return dict(out)
 def expon(a,cap):
  out=defaultdict(F,{(0,0):F(1)});term={(0,0):F(1)}
  for j in range(1,cap+1):
   term=convolve(term,a,cap)
   for k,v in term.items():out[k]+=v/math.factorial(j)
  return dict(out)
 for cap in range(1,10):
  X=expon({k:L[k]+D[k] for k in L},cap);Y=expon(L,cap);Z=convolve(Y,expon(D,cap),cap)
  assert all(X.get(k,0)==Z.get(k,0) for k in set(X)|set(Z));checks['exact_multiset_exponential']+=1
  norm=sum(abs(x) for x in L.values());delta=sum(abs(x) for x in D.values());diff=sum(abs(X.get(k,0)-Y.get(k,0)) for k in set(X)|set(Y));assert float(diff)<=math.exp(float(norm))*math.expm1(float(delta));checks['multiset_TV_bound']+=1
# finite Fejer block cap adverse: rigid spectrum vs repeated spectrum, showing prefix requirement
for n in (41,81,121):
 p=lambda j: n if j%n==0 else 0
 for start in range(1,3*n,n//4):
  energy=sum(p(j)**2 for j in range(start,start+n));assert energy==n*n; checks['clock_shifted_block']+=1
  assert n*n*n>energy;checks['repeated_prefix_adverse']+=1
print(json.dumps({'checks':dict(checks),'maximum_error':dict(errs),'scope':'finite ordered-word/tensor transport and exact truncated multiset algebra controls, not asymptotic or BGS proof'},indent=2,sort_keys=True))
