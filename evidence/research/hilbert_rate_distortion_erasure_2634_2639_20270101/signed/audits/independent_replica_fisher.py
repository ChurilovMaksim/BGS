"""Finite controls for independent analytic audit, no native spectral extrapolation."""
if not __debug__:
    raise RuntimeError("Run independent checks without Python optimization.")
import itertools, json, math
import numpy as np
from scipy.linalg import expm
rng=np.random.default_rng(20270101)
def require(cond):
    if not cond: raise AssertionError("independent replica/Fisher control failed")
def addB(d,p):
    return np.pad((1-p)*d,(0,1))+np.pad(p*d,(1,0))
out={}
# Direct full-position Fock measurement against the sea; ensembles may have interference.
cases=0; ratio=0
for D,n in [(5,3),(7,3),(8,3),(8,5)]:
 basis=list(itertools.combinations(range(D),n))
 pmat=np.exp(2j*np.pi*np.arange(D)[:,None]*np.arange(n)[None,:]/D)/np.sqrt(D)
 P=pmat@pmat.conj().T; Q=np.eye(D)-P
 phi=np.array([np.linalg.det(pmat[list(s)]) for s in basis]); basis0=list(itertools.combinations(range(D),n-1)); zpos={s:i for i,s in enumerate(basis0)}
 for eta in [0,.001,.04,.3,1]:
  for rep in range(5):
   a0=rng.normal(size=len(basis))+1j*rng.normal(size=len(basis));a0-=phi*np.vdot(phi,a0);a0/=np.linalg.norm(a0)
   v=math.sqrt(1-eta**2)*phi+eta*a0
   A=np.zeros((len(basis0),D),complex)
   for s,coef in zip(basis,v):
    for j,k in enumerate(s): A[zpos[s[:j]+s[j+1:]],k]+=(-1)**j*coef
   gamma=A.T@A.conj();require(abs(np.trace(gamma).real-n)<3e-12)
   for hits in [[],[1],[1,3],list(range(1,D,2)),list(range(D))]:
    T=np.diag(np.isin(range(D),hits).astype(float));counts=np.array([sum(j in hits for j in s) for s in basis])
    w1=np.sum(abs(np.cumsum(np.bincount(counts,weights=abs(v)**2-abs(phi)**2,minlength=n+1))[:-1]))
    a=max(0.,np.trace(gamma@Q@T@Q).real); b=max(0.,np.trace((P-P@gamma@P)@T).real);c=max(0.,np.trace(gamma@P@T@P).real)
    cap=2*math.sqrt(a*c)+a+b
    require(w1<=cap+2e-7)
    if cap>1e-6:ratio=max(ratio,w1/cap)
    cases+=1
out['fock_count_cases']=cases;out['largest_w1_to_bound']=ratio
# Finite CUE count using analytic interval Fourier matrix and its exact PB generating function.
cases=0; slack=1e10
for n in [5,7,9,13,21,41,81,123]:
 for L in sorted(set([2, min(5,n//2),n//2])):
  dif=np.subtract.outer(np.arange(n),np.arange(n));lam=np.clip(np.linalg.eigvalsh(L/n*np.sinc(L*dif/n)),0,1)
  dist=np.array([1.])
  for p in lam:dist=addB(dist,p)
  ii=np.subtract.outer(np.arange(n+1),np.arange(n+1));Dabs=np.sum(np.outer(dist,dist)*abs(ii));v=2*np.dot(lam,1-lam)
  require(v>=2/math.pi**2*math.log((L+1)/2)-2e-12)
  require(Dabs>=math.sqrt(v)/math.sqrt(3+1/v)-2e-12)
  slack=min(slack,Dabs-math.sqrt(v)/math.sqrt(3+1/v))
  cases+=1
out['cue_cases']=cases;out['smallest_count_slack']=slack
# Exact kinetic piecewise-linear interpolation at integer/half shell occupations.
cases=0
for n in range(1,100,2):
 k=n//2
 inside=sorted([m*m for m in range(-k,k+1)],reverse=True)
 outside=sorted([m*m for m in range(-2*n,2*n+1) if abs(m)>k])
 for j in range(2*n+1):
  r=j/2;r0=j//2;u=r-r0
  Ek=(sum(outside[:r0])-sum(inside[:r0]))+(u*(outside[r0]-inside[r0]) if u else 0)
  a0=r0*r0+r0%2; a1=(r0+1)**2+(r0+1)%2
  require(2*Ek==n*((1-u)*a0+u*a1) and 2*Ek>=n*r*r)
  cases+=1
out['exact_edge_interpolations']=cases
# Alcove monotonicity on lifts and uniform origin matching, including seam and long moves.
cases=0; vmax=-1
for n in [3,5,11,23]:
 for rep in range(180):
  x=np.sort(rng.uniform(0,n,n))+rng.uniform(-20,20)
  y=np.sort(rng.uniform(0,n,n))+rng.uniform(-20,20)
  def drift(t):
   dd=np.subtract.outer(t,t)*np.pi/n;np.fill_diagonal(dd,1)
   d=1/np.tan(dd);np.fill_diagonal(d,0);return d.sum(axis=1)*np.pi/n
  E=np.dot(x-y,drift(x)-drift(y));vmax=max(vmax,E);require(E<1e-8)
  for L in [0.,1.4,n*.5,n-.1]:
   u=np.unique(np.r_[0,n,np.mod(x,n),np.mod(x-L,n),np.mod(y,n),np.mod(y-L,n)])
   seg=(u[:-1]+u[1:])/2
   nx=(np.mod(x[:,None]-seg,n)<L).sum(axis=0);ny=(np.mod(y[:,None]-seg,n)<L).sum(axis=0)
   exact=np.dot(np.diff(u),abs(nx-ny))/n
   cap=2*np.sum(abs(np.mod(x-y+n/2,n)-n/2))/n;require(exact<=cap+1e-10)
   cases+=1
out['convex_drift_pairs']=720;out['origin_matching_checks']=cases;out['largest_drift_form']=vmax
# Direct entropy-production derivative vs weighted Bakry-Emery formula on CUE_3.
n=3;k=2*np.pi/n;M=48
theta=np.stack(np.meshgrid(*([2*np.pi*(np.arange(M)+.3)/M]*n),indexing='ij'),axis=-1).reshape(-1,n)
c=np.cos(theta);s=np.sin(theta)
q=np.prod(np.stack([np.sin((theta[:,i]-theta[:,j])/2)**2 for i in range(n) for j in range(i)],axis=-1),axis=1)
res=0.
for t in [-2,-.63,.37,1.3,2.1]:
 p=q*np.exp(t*c.sum(axis=1));p/=p.sum()
 grad=-t*k*s;norm=np.sum(grad**2,axis=1)
 Lu_over=(k*k/2)*(-n*t*c.sum(axis=1)+t*t*(s*s).sum(axis=1))
 grad_Lu_over=k**3/2*(n*t*s+2*t*t*s*c)
 deriv=np.dot(p,Lu_over*norm+2*np.sum(grad*grad_Lu_over,axis=1))
 hess_cost=t*t*k**4*(c*c).sum(axis=1)
 wall_cost=2*t*t*k**4*sum(np.cos((theta[:,i]+theta[:,j])/2)**2 for i in range(n) for j in range(i))
 cap=-np.dot(p,hess_cost+wall_cost)
 res=max(res,abs(deriv-cap));require(abs(deriv-cap)<2e-10)
out['full_wall_fisher_identities']=5;out['max_fisher_residual']=res
out['status']='PASS'
print(json.dumps(out,indent=2,sort_keys=True))
