"""Finite exact-structure controls for passive port recovery."""
import sys
if sys.flags.optimize: raise RuntimeError("Run without -O or -OO; assertions required.")
import json
import numpy as np
import mpmath as mp
mp.mp.dps=65
rng=np.random.default_rng(20270102)
poisson=detected=nonfalse=component=coupon=refined=0
def circ(a,b):return abs(np.angle(np.exp(1j*(a-b))))
def compress(theta,e):
    n=len(theta);w=e/e.sum();v=np.sqrt(w);Q=np.eye(n)-np.outer(v,v)
    A=Q@np.diag(np.exp(1j*theta))@Q
    z=np.linalg.eigvals(A);z=z[np.argsort(abs(z))[1:]]
    return z,w
for n in (5,9,17,31,53):
  for rep in range(10):
    theta=2*np.pi*(np.arange(n)+rng.uniform(-.12,.12,n))/n
    s=n*np.min(np.diff(np.r_[theta,theta[0]+2*np.pi]))
    eps=min(.25,s/12);B=16.;d=1e-3*eps**2/B
    centers=[]
    for j in range(n):
        e=rng.uniform(.8,1.2,n);e[j]=d/1000
        z,w=compress(theta,e)
        depth=-n*np.log(abs(z))
        cand=z[depth<=d]
        assert len(cand)>=1
        assert np.min(n*circ(np.angle(cand),theta[j]))<eps/4
        detected+=1
        for a in cand:
            assert np.min(n*circ(np.angle(a),theta))<eps
            centers.append(np.angle(a)); nonfalse+=1
        for a in z:
            lhs=(1-abs(a)**2)*np.sum(w/abs(a-np.exp(1j*theta))**2)
            if abs(lhs-1)>=1e-6:
                # near-boundary eigenvalues are ill-conditioned for subtracting
                # 1-|a|² in binary64; refine the actual secular root.
                lam=[mp.exp(1j*mp.mpf(float(t))) for t in theta]
                em=[mp.mpf(float(v)) for v in e]; wt=[v/sum(em) for v in em]
                zz=mp.mpc(float(a.real),float(a.imag))
                for _ in range(14):
                    f=sum(v/(zz-l) for v,l in zip(wt,lam))
                    fd=-sum(v/(zz-l)**2 for v,l in zip(wt,lam))
                    zz-=f/fd
                assert abs(zz-mp.mpc(float(a.real),float(a.imag)))<mp.mpf("1e-9")
                exact=(1-abs(zz)**2)*sum(v/abs(zz-l)**2 for v,l in zip(wt,lam))
                assert abs(exact-1)<mp.mpf("1e-40")
                refined+=1
            poisson+=1
    # connected components of selected centers; all true labels covered.
    groups=[[] for _ in range(n)]
    for a in centers:groups[int(np.argmin(circ(a,theta)))].append(a)
    assert all(groups)
    for i,grp in enumerate(groups):
      for a in grp:
        assert all(n*circ(a,b)<=2*eps+1e-8 for b in grp)
        assert all(n*circ(a,b)>2*eps for k,g in enumerate(groups) if k!=i for b in g)
        component+=1
# Exact marginal formula and its numerical lower, using log1p/expm1 stable.
for n in (2,3,41,10**4,10**8):
 for u in (1e-9,1e-5,.01,.1,1.):
    val=-np.expm1((n-1)*np.log1p(-u/n))
    assert val>=u/4
    coupon+=1
print(json.dumps({"actual_compression_poisson_identities":poisson,"high_precision_secular_refinements":refined,"true_site_detection_checks":detected,"no_false_selected_centers":nonfalse,"reconstruction_component_checks":component,"exact_marginal_coupon_controls":coupon,"scope":"finite controls only; no claimed native gap hypothesis","seed":20270102},sort_keys=True))
