import numpy as np, itertools, math,json
from collections import defaultdict
rng=np.random.default_rng(20261231);checks=defaultdict(int);errs=defaultdict(float)
def chk(key,e,tol=2e-10):
 e=float(abs(e)); checks[key]+=1;errs[key]=max(errs[key],e)
 if e>tol:raise AssertionError((key,e,tol))
# scalar uniform angular bound r|1-w| |R(w)|, derivative controls away from unit root
bound=0.;deriv=0.
for r in (3,5,11,23,47):
 for rad in (.2,.7,.95,.999,1-1e-7):
  theta=np.linspace(-np.pi,np.pi,401);w=rad*np.exp(1j*theta)
  f=sum(w**j/r for j in range(r,2*r)); fp=sum(j*w**(j-1)/r for j in range(r,2*r)); R=f/(1-f)
  bound=max(bound,max(abs(r*(1-w)*R))); deriv=max(deriv,max(abs(fp/(1-f)**2)*r*(1-rad)**2))
  assert max(abs(r*(1-w)*R))<5 and max(abs(fp/(1-f)**2)*r*(1-rad)**2)<3
  checks['scalar_R_grid']+=len(theta)
# Exact colored core determinant reduction and all color sums before memory for an Euler circuit
# chronology 0,1,2,0,3,4; one branch, two degree-one chains of 3 edges
for n in (2,3):
 d=n*n; J=np.exp(2j*np.pi*np.arange(d)[:,None]*np.arange(n)[None,:]/d)/np.sqrt(d)
 h=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); U=np.linalg.qr(h)[0]
 for r in (2,3):
  A=.81;C=.91; z=.73*np.exp(.32j); powers={j:J@np.linalg.matrix_power(U,j)@J.conj().T for j in range(r,2*r)}
  FA=sum((A*z)**j*powers[j]/r for j in range(r,2*r));FC=sum((C*z)**j*powers[j]/r for j in range(r,2*r)); v=[0,1,2,0,3,4] if d>=5 else [0,1,0,2]
  # general two arcs lengths
  split=v.index(0,1); m=len(v); nxt=v[1:]+v[:1]
  exact=0j
  for cols in itertools.product(range(r,2*r),repeat=m):
   vs=[(C/A)**j for j in cols]
   core=1-(np.prod(vs[:split])+np.prod(vs[split:]))/2
   P=np.zeros((max(v)+1,max(v)+1),complex); cnt=np.bincount(v)
   for a,b,w in zip(v,nxt,vs):P[a,b]+=w/cnt[a]
   chk('colored_branch_det',np.linalg.det(np.eye(len(P))-P)-core)
   exact+=core*np.prod([(A*z)**j*powers[j][b,a]/r for a,b,j in zip(v,nxt,cols)])
  s1=np.prod([FA[b,a] for a,b in zip(v[:split],nxt[:split])]);s2=np.prod([FA[b,a] for a,b in zip(v[split:],nxt[split:])])
  t1=np.prod([FC[b,a] for a,b in zip(v[:split],nxt[:split])]);t2=np.prod([FC[b,a] for a,b in zip(v[split:],nxt[split:])])
  chk('all_colors_before_memory',exact-(s1*s2-(t1*s2+s1*t2)/2))
  if abs(exact-(s1*s2-t1*t2))>1e-14:checks['wrong_core_mark_control']+=1
# Exact physical opening/closing/singleton gain identities with frame and arbitrary F
for n in (2,3,5):
 d=n*n; J=np.exp(2j*np.pi*np.arange(d)[:,None]*np.arange(n)[None,:]/d)/np.sqrt(d)
 Es=[np.outer(row.conj(),row) for row in J]
 for _ in range(10):
  F=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));F/=np.linalg.norm(F,2)
  O=np.vstack([F@E for E in Es]); C=np.hstack([E@F for E in Es])
  chk('open_gain_gram',np.linalg.norm(O.conj().T@O-sum(E@F.conj().T@F@E for E in Es)))
  chk('close_gain_gram',np.linalg.norm(C@C.conj().T-sum(E@F@F.conj().T@E for E in Es)))
  max_coh=max(np.linalg.norm(F@row.conj())**2*n for row in J) # row norm^2=1/n
  assert np.linalg.norm(O,2)**2<=max_coh/n+1e-10; checks['open_gain_bound']+=1
  max_coh_adj=max(np.linalg.norm(F.conj().T@row.conj())**2*n for row in J)
  assert np.linalg.norm(C,2)**2<=max_coh_adj/n+1e-10; checks['close_gain_bound']+=1
# canonical forest injectivity among equality partitions
for m in range(1,9):
 def rec(P,j):
  if j==m:yield P;return
  for i in range(len(P)): yield from rec(P[:i]+[P[i]+[j]]+P[i+1:],j+1)
  yield from rec(P+[[j]],j+1)
 byh=defaultdict(set)
 for P in rec([],0):
  forest=tuple(sorted((b[0],x) for b in P for x in b[1:]));h=m-len(P)
  assert len(forest)==h and forest not in byh[h];byh[h].add(forest);checks['canonical_forest']+=1
 for h,s in byh.items():assert len(s)<=math.comb(m*(m-1)//2,h)
print(json.dumps({'checks':dict(checks),'maximum_error':dict(errs),'max_scalar_R_scaled':bound,'max_radial_derivative_scaled':deriv,'scope':'bounded algebra/finite numeric checks, no asymptotic or BGS closure'},indent=2,sort_keys=True))
