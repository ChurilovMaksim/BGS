"""Finite actual-matrix, small-ball and correlated complex-Gamma inversion tests."""
import json, math, sys
import numpy as np
from scipy.special import gammainc
from scipy.integrate import quad
from pathlib import Path
rng=np.random.default_rng(20270102)
counts={}; maxima={}
def check(label, error, tol):
    e=float(abs(error))
    if not math.isfinite(e) or e>tol:
        raise RuntimeError(f"{label}: {e} > {tol}")
    counts[label]=counts.get(label,0)+1
    maxima[label]=max(e,maxima.get(label,0))
for n in range(2,15):
  for mode in range(4):
    for rep in range(6):
      angles=rng.uniform(-np.pi,np.pi,n)
      if mode==1: angles[1::2]=angles[::2][:len(angles[1::2])]
      if mode==2: angles[:]=angles[0]
      U=np.diag(np.exp(1j*angles))
      a=rng.normal(size=n)+1j*rng.normal(size=n); a/=np.linalg.norm(a)
      if mode==3: a[n//2:]=0; a/=np.linalg.norm(a)
      P=np.poly(np.diag(U)); p=P[-1]
      Q=sum(abs(a[j])**2*np.poly(np.delete(np.diag(U),j)) for j in range(n))
      zQ=np.r_[Q,0]; star=np.r_[0,np.conj(Q[::-1])]
      check("true_cofactor", np.max(abs(P-zQ-p*star)),3e-9)
      eigs={}
      for r in [0,.16,.48,.84,1]:
        A=U@(np.eye(n)-(1-r)*np.outer(a,a.conj()))
        eigs[r]=np.linalg.eigvals(A); R=np.poly(eigs[r])
        check("true_attenuation",np.max(abs(R-zQ-r*p*star)),3e-8)
        if r:
          pv=R[-1]/r
          check("finite_reversal",np.max(abs((R+pv*np.conj(R[::-1]))/(1+r)-P)),4e-8)
      if mode==0:
        r,s=.16,.84
        # Exact finite disk Blaschke formed from true attenuation eigenvalues.
        def L(z):return np.prod((z-eigs[r])/(1-np.conj(eigs[r])*z))
        fid=eigs[s][np.argmin(abs(eigs[s]))]
        omega=(s-r)/(1-r*s)/L(fid)
        check("fiducial_phase",abs(omega)-1,3e-8)
        for z in rng.uniform(.0,.85,5)*np.exp(1j*rng.uniform(-np.pi,np.pi,5)):
          b=omega*L(z); wr=(b+r)/(1+r*b)
          H=np.sum(abs(a)**2*(np.diag(U)+z)/(np.diag(U)-z))
          check("one_field_reconstruction",wr-(H-1)/(H+1),2e-8)
# Conditional small-ball exact CDF bound on real projection, including noncentral offsets and multiplicity.
for h in [.35,1,7,30]:
 for y in [1,2,7,31,100]:
  for q in [-y,-.3*y,0,.7*y,y]:
   coeff=2*y/(q*q+y*y)
   for m in [1,2,6,12]:
    for delta in [1e-5,.007,.13,.49]:
      for offset in [-1,0,h*.95,h+3]:
       radius=2*h*delta/(1-delta)
       lo=max(0,(h-offset-radius)/coeff); hi=max(0,(h-offset+radius)/coeff)
       prob=gammainc(m,hi)-gammainc(m,lo)
       check("small_ball_budget",max(0,prob-8*h*y*delta),2e-14)
# Independent direct quadrature of each complex Gamma transform; include nonlisted z=1.
for m in range(1,8):
 for x in [-3.5,-1,0,.7,2.1]:
  b=x/(1+x*x)
  for u in [-3.7,-.15,0,.53,2.9]:
   for z in [.21,.66,1]:
    def f(g):
      return np.exp(-2j*u*b*(g-m)-(1+2j*u*b)*(1/z-1)*g -g)*g**(m-1)/math.factorial(m-1)
    val=quad(lambda g:f(g).real,0,np.inf,epsabs=2e-11)[0]+1j*quad(lambda g:f(g).imag,0,np.inf,epsabs=2e-11)[0]
    target=(np.exp(2j*u*b)/(1+2j*u*b))**m*z**m
    check("gamma_quadrature",val-target,2e-8)
# Correlated integer weights and tag distribution; identify complex coefficients before dividing K.
patterns=[(m,n) for m in range(1,5) for n in range(1,4)]
for rep in range(60):
 probs=rng.dirichlet(np.ones(len(patterns)))
 tags=np.array([.6*m-.71*n+rng.uniform(-.1,.1) for m,n in patterns])
 xs=rng.uniform(-5,5,2); bs=xs/(1+xs*xs)
 u=rng.uniform(-4,4)
 ks=np.array([np.prod((np.exp(2j*u*bs)/(1+2j*u*bs))**np.array(p)) for p in patterns])
 zs=np.linspace(.13,.93,4); ws=np.linspace(.17,.91,3)
 design=np.array([[z**m*w**n for m,n in patterns] for z in zs for w in ws])
 ys=np.zeros(len(design),complex)
 for k,(z,w) in enumerate([(z,w) for z in zs for w in ws]):
  for prob,tag,p in zip(probs,tags,patterns):
   ss=(1+2j*u*bs)*(1/np.array([z,w])-1)
   ys[k]+=prob*np.exp(1j*u*(tag+2*np.dot(bs,p)))*np.prod((1+2j*u*bs+ss)**(-np.array(p)))
 recovered=np.linalg.solve(design,ys)/ks
 check("joint_correlated_tag",np.max(abs(recovered-probs*np.exp(1j*u*tags))),2e-7)
 # Distinct erroneous independent-tag product is falsified for this actual correlated mixture.
 fake=probs*np.sum(probs*np.exp(1j*u*tags))
 if np.max(abs(recovered-fake))<=1e-5: raise RuntimeError("unseparated false independent control")
 counts["wrong_independence_rejected"]=counts.get("wrong_independence_rejected",0)+1
# Nonzero product: log remainder decays quadratically at distant sites.
for u in [-5,-.4,.01,.9,6]:
 for R in [10,100,1000,10000]:
  xs=np.arange(R+1,2*R+1,dtype=float); b=xs/(1+xs*xs)
  t=2*u*b
  # Exact identity q-log has nonpositive real part and O(t^2) for real t.
  log=1j*t-np.log(1+1j*t)
  check("log_tail",max(0,abs(np.sum(log))-np.sum(t*t)),1e-12)
  check("nonpositive_log",max(0,np.max(log.real)),1e-12)
if len(sys.argv)>1 and sys.argv[1]=="--bad":
  check("intentional_refusal",1,0)
print(json.dumps({"counts":counts,"maximum_absolute_errors":maxima,"total":sum(counts.values()),"status":"PASS"},sort_keys=True,indent=2))
