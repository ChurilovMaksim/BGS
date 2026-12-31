import json
import numpy as np
rng=np.random.default_rng(20261230)
def check(ok, label):
    if not bool(ok): raise RuntimeError(label)
def adj(a): return a.conj().T
def cmat(m,n): return rng.normal(size=(m,n))+1j*rng.normal(size=(m,n))
def unit(n): return np.linalg.qr(cmat(n,n))[0]
def tn(a): return np.linalg.svd(a,compute_uv=False).sum()
def con(n):
    a=cmat(n,n)
    return a/max(1,np.linalg.norm(a,2))
def psd(n):
    a=cmat(n,n); b=a@adj(a);return b/np.trace(b).real
counts={"noncommuting_soft_resolvents":0,"coherent_cross_term":0,"head_mass_and_attenuation":0,"covariance_and_defect":0,"adverse_ungapped_cross":0}
maxratio={"resolvent":0.0,"cross":0.0}
for n in (3,5,8,13):
 for _ in range(55):
    B,C=psd(n),psd(n)
    for lam in (1e-8,1e-5,0.001,0.05,1,100):
       F=lambda a:a-lam*np.eye(n)+lam*lam*np.linalg.inv(a+lam*np.eye(n))
       ratio=tn(F(B)-F(C))/(2*tn(B-C));check(ratio<=1+1e-10,"trace Lipschitz")
       maxratio["resolvent"]=max(maxratio["resolvent"],float(ratio))
       U=unit(n); check(tn(F(U@B@adj(U))-U@F(B)@adj(U))<2e-10,"covariance")
       mass=np.trace(F(B)).real
       check(tn(U@F(B)@adj(U)-F(B))/mass<=2*tn(U@B@adj(U)-B)/mass+1e-8,"defect")
       counts["noncommuting_soft_resolvents"]+=1;counts["covariance_and_defect"]+=1
for d in (4,7,10,16):
 for k in (d,d+3,2*d):
  for _ in range(85):
    r=int(rng.integers(1,d));th=10**rng.uniform(-1.5,-0.2);gap=10**rng.uniform(1,5);tl=th/gap
    high=np.ones(r)*th*(1.1+rng.random(r));low=tl*rng.random(d-r)
    vals=np.concatenate((high,low)); vals/=vals.sum();th/=high.sum()+low.sum();tl=th/gap
    L=unit(d);R=unit(k)[:,:d]
    psi=(L*np.sqrt(vals))@R.T
    H=(L[:,:r]*np.sqrt(vals[:r]))@R[:,:r].T
    Z=(L[:,r:]*np.sqrt(vals[r:]))@R[:,r:].T
    A,B=con(d),con(k)
    val=abs(np.vdot(H,A@Z@B.T))**2
    check(val<=tl*r+1e-12,"coherent bound")
    maxratio["cross"]=max(maxratio["cross"],float(val/(tl*r)))
    check(abs(np.vdot(H,Z))<1e-12,"orthogonal extremes")
    counts["coherent_cross_term"]+=1
    lam=np.sqrt(th*tl);soft=vals**2/(vals+lam)
    check(soft[:r].sum()>=vals[:r].sum()/(1+gap**-.5)-1e-12,"mass")
    check(soft[r:].sum()<=gap**-.5*vals[r:].sum()+1e-12,"tail")
    check(np.sum(vals[:r]*(1-np.sqrt(vals[:r]/(vals[:r]+lam)))**2)<=gap**-1+1e-12,"attenuation")
    counts["head_mass_and_attenuation"]+=1
# Exact adversarial cancellation absent a gap: coherent Bell state annihilated
# by the positive exterior projector onto the difference of the two branches.
H=np.array([1,0,0,0],complex)/np.sqrt(2); Z=np.array([0,0,0,1],complex)/np.sqrt(2)
v=H-Z;E=np.outer(v,v.conj())
check(np.vdot(H,E@H).real>0.24 and np.vdot(H+Z,E@(H+Z)).real<1e-12,"negative control")
counts["adverse_ungapped_cross"]+=1
print(json.dumps({"result":"PASS","source_sha256":"597a4c059267922daf2b03ee1ef9f08e8173b47b24bd9ba09737283347d98068","controls":counts,"max_ratio":maxratio},sort_keys=True,indent=2))
