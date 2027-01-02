"""Independent physical polynomial, one interior fiducial, and inverse two-dimensional tagged PGF tests."""
if not __debug__: raise RuntimeError('Assertions must be enabled.')
import math,json,itertools
import numpy as np
from scipy.special import roots_genlaguerre,gamma,gammainc
rng=np.random.default_rng(2027010247);rng2=np.random.default_rng(177)
rev=lambda p:np.asarray(p,complex)[::-1].conj()
polys=phase=zero=0;worst=0.;falsefid=0
for n in (3,5,7,9):
 for draw in range(9):
  # True spectra include exact dark eigenspaces and noncyclic vectors in some trials.
  mult=[2,1]+[1]*(n-3) if draw%2 else [1]*n;ns=len(mult);ang=2*np.pi*(np.arange(ns)+rng.uniform(-.18,.18,ns))/ns;z=np.exp(1j*ang);ew=np.exp(rng.uniform(-1,1,ns));ew[0]=ew[0] if draw%3 else 0;ew/=sum(ew);zt=np.repeat(z,mult);P=np.poly(zt);v=np.concatenate([np.full(m,np.sqrt(w/m)) for m,w in zip(mult,ew)]);U=np.diag(zt);Q=sum(w*np.poly(np.delete(zt,sum(mult[:i]))) for i,w in enumerate(ew));p=P[-1];assert np.linalg.norm(np.r_[Q,0]+p*np.r_[0,rev(Q)]-P)<4e-12
  active=np.nonzero(ew>0)[0];za=z[active];va=ew[active];Pa=np.poly(za);pr=Pa[-1];Qa=sum(w*np.atleast_1d(np.poly(np.delete(za,i))) for i,w in enumerate(va));W=lambda v:-v*np.polyval(Qa,v)/(pr*np.polyval(rev(Qa),v));matp=lambda a:U@(np.eye(n)-(1-a)*np.outer(v,v.conj()))
  for r,s in ((0.,.39),(.12,.73),(.49,.86)):
   for a in [r,s,1.]:
    pcor=np.r_[Q,0]+a*p*np.r_[0,rev(Q)];ptrue=np.poly(matp(a));assert np.linalg.norm(pcor-ptrue)<6e-12
    if a>0: assert np.linalg.norm((ptrue+ptrue[-1]/a*rev(ptrue))/(1+a)-P)<2e-11
    polys+=1
   zr=np.roots(np.r_[Qa,0]+r*pr*np.r_[0,rev(Qa)]);zs=np.roots(np.r_[Qa,0]+s*pr*np.r_[0,rev(Qa)]);assert max(abs(zr))<1 and max(abs(zs))<1
   L=lambda v:np.prod((v-zr)/(1-zr.conj()*v));q=zs[rng.integers(len(zs))];omega=(s-r)/(1-r*s)/L(q);assert abs(abs(omega)-1)<8e-12
   for val in [-.27+.14j,.17-.32j,.6j,0.,.59-.12j]:
    wr=(omega*L(val)+r)/(1+r*omega*L(val));err=abs(wr-W(val));assert err<7e-12;worst=max(worst,err);phase+=1
   # Another row's zero is not a valid fiducial (even for same U).
   ew2=va[::-1];Q2=sum(w*np.atleast_1d(np.poly(np.delete(za,i))) for i,w in enumerate(ew2));q2=np.roots(np.r_[Q2,0]+s*pr*np.r_[0,rev(Q2)])[0];falsefid+=abs(abs((s-r)/(1-r*s)/L(q2))-1)>1.e-6
# Direct Gamma integration first, then recover finite joint complex mass/tag coefficients via a Vandermonde inversion, not by using the closed transform as data.
quad=inv=tagadverse=0;mx=0.;amp=0
zs=np.array([.31,.57,.88]);V=np.asarray([zz**np.arange(1,4) for zz in zs]);units=np.array([0.,.37,-.81,1.2]);grids={m:roots_genlaguerre(124,m-1) for m in (1,2,3)}
for bx,by in ((.5,-.4),(-.3,.5),(.12,.13),(.15,-.5)):
 for rep in range(3):
  prob=rng2.uniform(.01,1,(3,3));prob/=prob.sum();cs=rng2.uniform(-2,2,(3,3));ms=np.arange(1,4)
  for u in units:
   obs=np.zeros((3,3),complex);expected=np.zeros_like(obs);expected_tag=prob*np.exp(1j*u*cs);K=np.ones_like(obs)
   for axis,b in enumerate((bx,by)):
    fac=(np.exp(2j*u*b)/(1+2j*u*b))**ms;K*=fac[:,None] if axis==0 else fac[None,:]
   for i,x in enumerate(zs):
    for j,y in enumerate(zs):
     for m,n in itertools.product((1,2,3),repeat=2):
      # Direct integrand J=c−2b(G−m) on genuine Gamma row; two weighted real Laguerre integrals.
      val=expected_tag[m-1,n-1]
      for b,m0,z in ((bx,m,x),(by,n,y)):
       g,w=grids[m0];val*=sum(w*np.exp(-2j*u*b*(g-m0)-(1+2j*u*b)*(1/z-1)*g))/gamma(m0)
      obs[i,j]+=val;expected[i,j]+=expected_tag[m-1,n-1]*K[m-1,n-1]*x**m*y**n;quad+=1
   assert np.max(abs(obs-expected))<1e-12;recovered=np.linalg.solve(V,np.linalg.solve(V,obs).T).T;err=np.max(abs(recovered/K-expected_tag));assert err<1e-9;mx=max(mx,float(err));inv+=1
   if u:adverse=prob*np.sum(expected_tag);tagadverse+=np.max(abs(recovered/K-adverse))>.012
# Numerical finite one-site conditional small-ball guard, includes vanishing coefficients and several shapes.
for q,y,h,m,rest,delta in itertools.product([0.,3.],[3.,12.,44.],[1,1.7],[1,2,4],[-.7,.3,1.8],[.001,.005,.03]):
 b=2*y/(q*q+y*y);a=max(0.,(h-4*h*delta-rest)/b);c=max(0.,(h+4*h*delta-rest)/b);p=gammainc(m,c)-gammainc(m,a);assert p<=8*h*y*delta+1e-14;amp+=1
assert falsefid>90 and tagadverse>25
print(json.dumps(dict(full_characteristic_and_reversal_checks=polys,one_fiducial_reconstructions=phase,max_one_fiducial_error=worst,wrong_independent_row_fiducials_rejected=int(falsefid),direct_complex_gamma_integrals=quad,joint_complex_Fourier_PGF_inversions=inv,max_deconvolved_coefficient_error=mx,wrong_independent_tag_falsified=int(tagadverse),finite_Borel_Cantelli_conditional_windows=amp),sort_keys=True,indent=2))
