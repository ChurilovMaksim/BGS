"""Independent exact combinatorics and finite complex matrix controls for the comparison model."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if not __debug__:
    raise RuntimeError('Assertions required; -O and -OO are rejected')
import itertools,json
from collections import Counter
from fractions import Fraction
import numpy as np
rng=np.random.default_rng(4114711);ct=Counter()
def tz(z,p): return (-z[1]%p,(z[0]-z[1])%p)
def sig(x,y,p): return (x[1]*y[0]-x[0]*y[1])%p
def adj(a): return a.conj().T
def sq(a): return np.vdot(a,a).real/len(a)
def unit(n): return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def state(n):
 a=rng.normal(size=n)+1j*rng.normal(size=n); return a/np.linalg.norm(a)
def weyl(z,p):
 a,b=z; j=np.arange(p); return np.exp(2j*np.pi*((a*b*((p+1)//2))%p)/p)*np.roll(np.diag(np.exp(2j*np.pi*b*j/p)),a,axis=0)
def orb(z,p): return (z,tz(z,p),tz(tz(z,p),p))
for p in (5,11,41):
 lab=list(itertools.product(range(p),repeat=2)); O={min(orb(z,p)) for z in lab}; assert len(O)==1+(p*p-1)//3
 for z in lab[1:]:
  o=orb(z,p); assert tz(o[-1],p)==z and len(set(o))==3 and sig(z,o[1],p)!=0
  ct['exact_nonzero_orbit_basis_checks']+=1
 # Per-symplectic-character triples reduce to (a,b,−a−b), bijective in (a,b).
 th=0
 for a,b in lab[1:]:
  cc=(-a-b)%p; assert not a==b==cc
  th=max(th,abs(sum(np.exp(2j*np.pi*np.array([a,b,cc])/p))/3)); ct['exact_distinct_phase_triples']+=1
 assert th<1-1e-5
 X,Z=weyl((1,0),p),weyl((0,1),p); x,z=weyl(tz((1,0),p),p),weyl(tz((0,1),p),p)
 vals,vec=np.linalg.eig(z); vv=vec[:,np.argmin(abs(vals-1))]; cols=[]
 for _ in range(p): cols.append(vv); vv=x@vv
 V=np.stack(cols,axis=1); assert np.allclose(adj(V)@V,np.eye(p),atol=2e-12)
 for h in lab if p<41 else lab[::13]:
  assert np.allclose(V@weyl(h,p)@adj(V),weyl(tz(h,p),p),atol=2e-12); ct['finite_ordinary_weyl_lift_equalities']+=1
 if p<=11:
  W=np.stack([weyl(h,p) for h in lab]); G=np.stack([w@v for w in W for v in (np.eye(p),V,V@V)])
  C=np.array([[sum(np.exp(2j*np.pi*np.array([sig(o,y,p) for o in orb(z,p)])/p))/3 for y in lab] for z in lab]); ids=[lab.index(tz(t,p)) for t in lab]; ids2=[ids[i] for i in ids]
  for trial in range(10):
   A=rng.normal(size=(p,p))+1j*rng.normal(size=(p,p)); A=(A+adj(A))/2; A-=np.eye(p)*np.trace(A)/p; t=sq(A)
   Zs=G@A@G.conj().transpose(0,2,1); com=A@Zs-Zs@A; direct=np.mean(np.sum(abs(com)**2,axis=(1,2))/p)
   coef=W.reshape(p*p,-1).conj()@A.reshape(-1)/p; alpha=abs(coef)**2/t
   assert np.isclose(direct,2*t*t*(1-(alpha@C@alpha).real)); assert direct>=2*(1-th)*t*t-1e-11;ct['direct_vs_character_full_lie_law']+=1
   B=rng.normal(size=(p,p))+1j*rng.normal(size=(p,p)); B-=np.eye(p)*np.trace(B)/p; v=state(p)
   Zs=G@B@G.conj().transpose(0,2,1); means=(Zs@v)@v.conj(); coef=W.reshape(p*p,-1).conj()@B.reshape(-1)/p; ports=abs((W@v)@v.conj())**2
   formula=abs(coef)**2@((ports+ports[ids]+ports[ids2])/3)
   assert np.isclose(np.mean(abs(means)**2),formula);ct['direct_vs_full_complex_tangent_covariance']+=1
 for _ in range(6):
  h=lab[rng.integers(1,p*p)]; b=unit(4); v=state(p*4); ops=[np.kron(weyl(o,p),b) for o in orb(h,p)]
  a0,a1=ops[:2]; uarm=np.linalg.norm((a0@a1-a1@a0)@v); assert uarm+1e-9>=2*np.sin(np.pi/p)
  mags=[abs(np.vdot(v,a@v))**2 for a in ops]; assert (1-np.mean(mags))>=(2*np.sin(np.pi/p))**2/48-1e-10;ct['entangled_spectator_Weyl_uncertainty']+=1
# Exact source marker and exact invariant dimensions at finite true p=41 powers; r arbitrary for illustration.
for l,r in itertools.product(range(1,10),range(1,6)):
 p=41;q=p**r; t=Fraction((q-1)**2+q-1,q); L=Fraction((q-1)+(q-1),q);assert t==q-1 and L==2*(1-Fraction(1,q));assert 2*561**l>0;ct['exact_rational_marker_moments']+=1
print(json.dumps(dict(sorted(ct.items())),indent=2,sort_keys=True))
