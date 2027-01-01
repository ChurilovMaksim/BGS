if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from pathlib import Path
import math,hashlib
from fractions import Fraction as Q
from itertools import product
import numpy as np
B=Path(__file__).resolve().parents[2]/'root_bott'
proofs={'native_all_order_distinct_tensor_transversality_positive_joint_pencil.md':'d4b9070c5669d6ef6fa69ea76a4ab24bd45c1ee2aabe68e75807ac6c3d0e7312',
'native_exact_all_partition_tensor_transversality_schur_power.md':'61f5c8bec3ee1ec23f71f4d2ff499b3b55d0193f43f8c145c4b46518e0850409'}
assert all(hashlib.sha256((B/f).read_bytes()).hexdigest()==sha for f,sha in proofs.items())
rng=np.random.default_rng(42)
def adj(a):return a.conj().T
def pattern(t):
  d={}
  return tuple(d.setdefault(x,len(d)) for x in t)
def un(n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
# Exact rational polynomial divided differences.
nd=0
for roots in ((Q(1),Q(2)),(Q(1),Q(4),Q(7)),(Q(-2),Q(1),Q(3),Q(11))):
 c=[Q(1)]
 for r in roots:
    nxt=[Q(0)]*(len(c)+1)
    for i,x in enumerate(c):nxt[i]-=r*x;nxt[i+1]+=x
    c=nxt
 for x,y in product(roots,repeat=2):
    val=sum(c[a]*sum(x**(a-1-h)*y**h for h in range(a)) for a in range(1,len(c)))
    assert val==(math.prod(x-z for z in roots if z!=x) if x==y else 0)
    nd+=1
# Nonnormal mixed-transpose projection factorization over every exact partition.
np0=0
for n,k in ((2,4),(3,3),(3,4),(3,5),(4,3)):
 V=un(n)@np.diag(np.linspace(.7,1.3,n))@un(n)
 Vi=np.linalg.inv(V);z=np.linspace(.7,2.4,n)+.1j
 # Near-position flag gives nonnormal matrix with every matching partition compression invertible.
 V=np.eye(n)+.05*V
 Vi=np.linalg.inv(V)
 Ps=[np.outer(V[:,j],Vi[j,:]) for j in range(n)]
 T=[(j%2)==1 for j in range(k)]
 tots=list(product(range(n),repeat=k));groups={}
 for i,x in enumerate(tots):groups.setdefault(pattern(x),[]).append((i,x))
 for pi,grp in groups.items():
    inds=[i for i,_ in grp];d=len(inds);Rv=np.zeros((d,d),complex);Dv=Rv.copy()
    reps=[pi.index(a) for a in sorted(set(pi))]
    for _,labels in grp:
       fac=np.ones((d,d),complex)
       for idx,b in enumerate(labels):
          P=Ps[b].T if T[idx] else Ps[b]
          coord=[x[idx] for _,x in grp]
          fac*=P[np.ix_(coord,coord)]
       weight=1+0j
       for i,j in enumerate(reps):
           # equal roots contribute product derivative in nonrepresentative slots
           z0=z[labels[j]];der=math.prod(z0-zz for zz in z if zz!=z0)
           weight*=der**(pi.count(pi[j])-1)
           for j2 in reps[i+1:]:weight*=z[labels[j]]-z[labels[j2]]
       Rv+=fac;Dv+=fac*weight
    assert np.linalg.matrix_rank(Rv,tol=1e-10)==d
    assert np.linalg.matrix_rank(Dv,tol=1e-10)==d
    np0+=1
# Positive rational sensors and noncommuting block rank surgery.
nr=ns=0
for n in (3,7,13,35):
 for k in (2,3,5):
  Gs=[(x:=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)),(x+adj(x))/2)[1] for j in range(k-1)]
  for b in (1,min(3,n-1)):
   r=.5;mmax=math.sqrt((1+r)/(1-r));alphas=rng.uniform(-np.pi,np.pi,k-1)
   def fun(G,a):
      val,V=np.linalg.eigh(G);w=np.exp(-1j*a)
      z=np.sqrt(1-r*r)*val/((1-r*w)-1j*(1+r*w)*val)
      assert np.max(abs(z))<=mmax+1e-9
      c=(1+1j*val)/(1-1j*val);q=val**2/(1+val**2)
      assert np.max(abs(abs(z)**2-q*(1-r*r)/abs(1-r*w*c)**2))<1e-9
      return (V*z)@adj(V)
   Z=np.eye(n,dtype=complex);Y=np.eye(n-b,dtype=complex)
   W=un(n)
   for G,a in zip(Gs,alphas):
      G=adj(W)@G@W
      Z=Z@fun(G,a);Y=Y@fun(G[:n-b,:n-b],a);ns+=1
   response=lambda X:np.linalg.norm(X,'fro')**2/n
   assert abs(response(Z)-response(Y))<=(8*(k-1)+1)*mmax**(2*(k-1))*b/n+1e-8
   nr+=1
for n in (3,5,7):
 F=np.exp(2j*np.pi*np.outer(np.arange(n),np.arange(n))/n)/np.sqrt(n)
 assert np.linalg.matrix_rank(abs(F)**2,tol=1e-8)==1
print(proofs)
print(f"PASS exact divided difference {nd}, nonnormal equality partitions {np0}, complex sensor {ns}, noncommuting rank surgery {nr}; no native limit evaluated.")
