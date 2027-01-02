"""Finite equalities and hostile controls for the directed once-counted W6 mask and cycle observables.
No sampling of an asymptotic trace or simulation of literal positive physical pressure is inferred.
"""
from pathlib import Path
from collections import Counter
import math, json, hashlib, itertools
import numpy as np
from scipy.special import gammaln
cnt=Counter(); neg=Counter(); rng=np.random.default_rng(20270102)
def ok(k,v,n=1):
 if not bool(np.all(v)): raise ArithmeticError(k)
 cnt[k]+=n
def near(k,x,y,t=1e-10):
 x,y=np.broadcast_arrays(x,y);ok(k,np.max(abs(x*1-y*1))<t,x.size)
def witness(k,x):
 if bool(x):neg[k]+=1
def readonly_hash(p,sha): ok("source pin",hashlib.sha256(Path(p).read_bytes()).hexdigest()==sha)
readonly_hash("jan2-signed-residual/native_cold_complement_escape_pressure_and_uniform_poisson_closure.md","099cab64a629e3a90960cd6b732bb3f08f44b2bf0b5ec8f1b97fa5752d68b2d1")
readonly_hash("jan2-signed-residual/native_cold_complement_escape_pressure_and_uniform_poisson_closure_scoped.md","1ea2ca17f938dcd4b52904b515537b32c1fcff163b193b67d1b7aa0d63c8e07b")
# Compute points from definition Fix L^m directly, without subgroup generators, flags from successive lifts.
L=np.array([[3,-4],[-2,3]],np.int64)
def native(m):
 M=np.linalg.matrix_power(L,m)-np.eye(2,dtype=np.int64);d=abs(round(np.linalg.det(M))); g=np.indices((d,d)).reshape(2,-1).T
 g=g[((g@M.T)%d==0).all(axis=1)];ok("native group cardinality",len(g)==d);labels={tuple(p):i for i,p in enumerate(g)}
 rot=np.array([labels[tuple((L@p)%d)] for p in g]); n=np.arange(d); sht=[n]
 for t in range(m):sht.append(rot[sht[-1]])
 near("periodic shifts",sht[-1],n); orbit=np.zeros((d,d),bool);
 for h in sht[:-1]:orbit[n,h]=1
 per=orbit.sum(axis=1);imm=per[:,None]!=m; c=(g+d//2)%d-d//2;cr=(c[rot]==c@L.T).all(axis=1)
 diff=np.array([[labels[tuple((p-q)%d)] for q in g] for p in g]); pi=(1+.09*np.cos(1+np.min(sht,axis=0)))**2;pi/=pi.sum()
 for v in range(1,m+1):
  clean=np.logical_and.reduce([cr[sh] for sh in sht[:v]]); union=np.zeros((d,d),bool);single=clean[diff]
  for sh in sht[:-1]:
   for sx in sht[:-1]:union|=single[np.ix_(sh,sx)]
  # Double orientation is not symmetrized. Complement's same-geometric pairs are all inserted.
  bad=orbit | (~imm & ~imm.T & union)
  w=np.sqrt(pi);mass=w[:,None]**2*w[None,:]**2;p=np.sum(mass*bad)
  ok("same geometry includes every longer or shorter orbit",np.all(bad[orbit]),orbit.sum()); ok("contamination only distinct improper",np.all((~bad&single)<=((imm|imm.T)&~orbit)),d*d)
  cfull=np.sum(mass*single);imp=np.sum(mass*single*((imm|imm.T)&~orbit));ok("one alignment minus distinct proper lower bound",p>=cfull-imp-1e-14)
  if v==m: near("entire clean zero only",single,np.eye(d,dtype=bool));near("entire overlap only orbit mates",bad,orbit)
  witness("improper false delete",np.any((imm|imm.T)&union&~bad));witness("summed alignment wrongly overcounts",np.sum(mass*union)<m*m*cfull-1e-8)
  for k in (3,4,7):
   K=w[:,None]*(~bad)*w[None,:];source=np.linalg.matrix_power((~bad)*pi[None,:],k);near("native stochastic representation cyclic zero count",np.trace(source),np.trace(np.linalg.matrix_power(K,k)))
# exact small periodic pressure pressure row from normalized full two-symbol Markov kernel.
F=np.array([[.64,.36],[.43,.57]]);r=max(np.linalg.eigvals(F*F).real);rat=[]
for m in range(1,13):
 x=np.array(list(itertools.product([0,1],repeat=m)));shift=np.roll(x,-1,axis=1); fac=F[x,shift]
 for v in range(m+1):
  z=np.sum(np.prod(fac,axis=1)*np.prod(fac[:,:v],axis=1));t=np.trace(np.linalg.matrix_power(F*F,v)@np.linalg.matrix_power(F,m-v));near("nonconstant two-temperature periodic partition includes both endpoints",z,t)
  rat.append(float(z/r**v));witness("squaring total partition not collision pressure",v>0 and abs(z-np.sum(fac.prod(axis=1))**2)>1e-4)
ok("finite Gibbs pressure empirical bounded factor",min(rat)>.45 and max(rat)<2.1)
for m in range(1,4):native(m)
# All-count distribution by exact finite polynomial-matrix Fourier inversion, independent explicit enumerations on n<=5.
for n in (3,4,5,13,31,53):
 for k in (3,4,7,17,68):
  pi=1+rng.random(n);pi/=pi.sum(); w=np.sqrt(pi); phase=np.exp(2j*np.pi*rng.random(n)); beta=w*phase;raw=beta[:,None]*beta[None,:].conj()
  bad=np.eye(n,dtype=bool); a=rng.permutation(n);bad[np.arange(n),a]=True; b=rng.random((n,n));bad|=b<(.03 if n>15 else .04)
  p=float(pi@bad@pi);d=max(max(pi@bad),max(bad@pi));Q=bad*w[:,None]*w[None,:];K=np.outer(w,w)-Q;spec=np.linalg.eigvals(K);rho=float(np.max(abs(spec)));ok("weighted Schur",np.linalg.norm(Q,2)<=d+1e-12);ok("offdiagonal Schur left and right",max(np.linalg.norm(Q@w)**2,np.linalg.norm(Q.T@w)**2)<=d*p+1e-12)
  if d<.25:ok("first pole relative error",abs(1-rho-p)<=2*d*p+1e-12);ok("all remaining eigenvalues",np.sort(np.abs(spec))[-2]<=d+1e-12)
  # Distribution inversion keeps both zero links and largest possible degree distinct; tr(G(z)^k).
  if n>=30 and k>17:continue
  t=np.exp(2j*np.pi*np.arange(k+1)/(k+1))
  phi=np.array([np.trace(np.linalg.matrix_power((1+(z-1)*bad)*pi[None,:],k)) for z in t]);law=(np.fft.fft(phi)/(k+1)).real
  near("directed cycle characteristic zero",law[0],np.trace(np.linalg.matrix_power(K,k)));near("mean E·p",np.arange(k+1)@law,k*p,1e-8);ok("law nonnegative",min(law)>-3e-13)
  pois=np.exp(-k*p+np.arange(k+1)*math.log(k*p)-gammaln(1+np.arange(k+1)));tv=.5*(sum(abs(law-pois))+1-sum(pois));ok("full count TV including Poisson's upper tail",tv<=3*(1-math.exp(-k*p))*(p+d)+2e-12)
  if n<=5 and k<=7:
   xx=np.array(list(itertools.product(range(n),repeat=k)));E=bad[xx,np.roll(xx,-1,axis=1)].sum(axis=1);Ex=np.bincount(E,weights=np.prod(pi[xx],axis=1),minlength=k+1);near("every cycle composition direct enumeration",law,Ex);witness("boundary symmetry would alter count",[True for _ in [0] if np.max(abs(bad.astype(int)-bad.T))>0]!=[])
   y=np.array(list(itertools.product(range(n),repeat=k+1)));f=np.exp(2j*np.pi*rng.random(n));g=np.exp(2j*np.pi*rng.random(n));q=beta*f;u=(beta*g).conj()
   weights=q[y[:,0]]*u[y[:,-1]]*np.prod(pi[y[:,1:-1]],axis=1);badct=bad[y[:,:-1],y[:,1:]].sum(axis=1)
   openlaw=np.array([sum(weights[badct==tt]) for tt in range(k+1)])
   cp=raw*(~bad);near("signed pins k links exact zero-hit expression",openlaw[0],f@(np.linalg.matrix_power(cp,k))@g.conj(),1e-8)
   inner=bad[y[:,1:-2],y[:,2:-1]].sum(axis=1);nof=np.array([sum(weights[inner==tt]) for tt in range(k+1)]);near("signed total sum independent k",sum(nof),sum(q)*sum(u),2e-8)
   # alpha, beta are signed end hit masses. TV bound handles dependence of the two ends of k=2 by conditioning.
   l=max(abs(q@bad));h=max(abs(bad@u));cap=max(abs(sum(q)),abs(sum(u)));ok("signed endpoint tensor independent of inside and chain length",sum(abs(openlaw-nof))<=2*(l+h)*cap+4*l*h+1e-8)
   witness("end conditional cap cannot be dropped",abs(openlaw[0]-nof[0])>1e-3)
  witness("spectral gap not exactly p",abs(1-rho-p)>1e-7)
ok("required test branches ran",all(cnt[k]>0 for k in ("first pole relative error","all remaining eigenvalues","signed pins k links exact zero-hit expression")))
for k in ("boundary symmetry would alter count","end conditional cap cannot be dropped","squaring total partition not collision pressure","spectral gap not exactly p","summed alignment wrongly overcounts","improper false delete"):ok("negative control "+k,neg[k]>0)
print(json.dumps({"checks":{k:int(v) for k,v in cnt.items()},"negatives":{k:int(v) for k,v in neg.items()},"total":int(sum(cnt.values())),"two_temperature_finite_pressure_ratio_range":(min(rat),max(rat)),"scope":"True small root masks and period cuts; arbitrary nonconstant Markov pressure stress and directed complex K tests. No validation of the native asymptotic pressure by finite tests."},sort_keys=True,indent=2))
