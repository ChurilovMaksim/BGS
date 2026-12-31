import numpy as np,json
rng=np.random.default_rng(411268)
L=np.array([[3.,2.],[4.,3.]])
lam=3+2*np.sqrt(2); Ps=(lam*np.eye(2)-L)/(lam-1/lam); Pu=np.eye(2)-Ps
center=lambda x:x-np.rint(x)
# Independently find stable/unstable approximate scalar targets via quadratic rotation.
cover=0;worst=0.;edit=0;max_tail=0.
for M in [8,17,31,50,73,109,167,245]:
 grid=np.arange(-M,M+1)
 def find(P,x):
  # row0 nonzero; choose integer first entry nearest desired scalar for each second entry
  a,b=P[0];k0=np.rint((x[0]-b*grid)/a).astype(int);v=np.c_[k0,grid]
  i=np.argmin(np.max(abs(v@P.T-x),axis=1));return v[i]
 for _ in range(50):
  x=rng.random(2)-.5;k=find(Ps,Ps@x);n=find(Pu,-Pu@x);m=k+n;z=Ps@m-n
  err=np.max(abs(z-x));assert err<3/M;worst=max(worst,M*err);cover+=1
  # Signed relation plus three independently approximated edits implies fourth close.
  xs=rng.random((3,2))-.5; target=np.array([[0,0],[.5,0],[0,.5],[.5,.5]])
  xs=np.r_[xs,[center(xs[0]+xs[1]-xs[2])]]
  mids=[]
  for i in range(3):
   x=center(target[i]-xs[i]);m=find(Ps,Ps@x)+find(Pu,-Pu@x);mids.append(m)
  mids=np.array(mids);mids=np.r_[mids,[mids[0]+mids[1]-mids[2]]]
  shifted=center(xs+mids@Ps.T)
  assert np.max(abs(center(shifted[0]+shifted[1]-shifted[2]-shifted[3])))<1e-10
  assert np.max(abs(center(shifted-target)))<=9/M;edit+=1
  # homoclinic tail in stable and negative unstable exact lifts
  k=int(np.ceil(np.log(M)/np.log(lam)))
  tail=sum(min(1,np.linalg.norm(Ps@m)*lam**(-j))+min(1,np.linalg.norm(Pu@m)*lam**(-j)) for j in range(k+1,k+60));max_tail=max(max_tail,tail)
# Discrete exact relative-independent density identity with common factor shifts.
rn=0;maxrn=0.
for d in [3,5,7,9,13]:
 for _ in range(20):
  mu=rng.random(d)+.01;mu/=sum(mu);rho=np.outer(mu,mu)
  A,B=np.indices((d,d));factor=(A+B)%d
  sig=np.array([rho[factor==t].sum() for t in range(d)])
  t1,t2,t3=rng.integers(d,size=3);t4=(t1+t2-t3)%d
  rA=np.roll(rho,(int(t1),int(t2)),axis=(0,1));rB=np.roll(rho,(int(t3),int(t4)),axis=(0,1));g=np.roll(sig,int((t1+t2)%d))/sig
  fA=rA/rho;fB=rB/rho
  for a,b,c in rng.integers(d,size=(30,3)):
   e=(a+b-c)%d;t=(a+b)%d
   nu=rho[a,b]*rho[c,e]/sig[t]
   nuprime=rho[(a-t1)%d,(b-t2)%d]*rho[(c-t3)%d,(e-t4)%d]/sig[(t-t1-t2)%d]
   ratio=nuprime/nu;rhs=fA[a,b]*fB[c,e]/g[t]
   maxrn=max(maxrn,abs(ratio/rhs-1));assert np.isclose(ratio,rhs);rn+=1
# Exact algebra of balanced squeezes; unequal raw directional winners can yield one combined winner.
sq=0;wrong=0;err=0
for _ in range(400):
 n=int(rng.integers(10,300));a=np.exp(rng.uniform(1,2,size=(4,2))*n*.5);h=.001/np.max(a[:,0]*a[:,1]);r=np.sqrt(h*a[:,1]/a[:,0]);s=np.sqrt(h*a[:,0]*a[:,1]);e=np.max(abs(r*a[:,0]-s)+abs(h/r*a[:,1]-s));assert e<1e-14;err=max(err,e);sq+=1
 if np.argmax(a[:,0])!=np.argmax(a[:,1]):wrong+=1
print(json.dumps(dict(quadratic_cover_checks=cover,cover_M_error=worst,exact_signed_edits=edit,max_tail=max_tail,RN_factor_checks=rn,max_relative_RN_error=maxrn,squeeze_checks=sq,distinct_raw_winner_controls=wrong,max_squeeze_error=err)))
