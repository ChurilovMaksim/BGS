"""Finite diagnostics of exact window frame algebra, including wraps, nonperiodic test transport, and necessity at an actual m-step native clock, not the N→∞ result."""
from collections import Counter
from pathlib import Path
import math,itertools,hashlib,json,numpy as np
C=Counter();A=Counter();pk={}
def ck(k,t,n=1):
 if not bool(np.all(t)):raise ValueError(k)
 C[k]+=int(n)
def wit(k,t):A[k]+=int(t)
def near(k,x,y,tol=4e-9):
 x,y=np.broadcast_arrays(x,y);e=float(np.max(abs(x-y)));pk[k]=max(pk.get(k,0),e);ck(k,e<tol,x.size)
sha='0fe42b1ca3cf266b879b3848fa4e2506d66e121ae8e05797b2549431b7c6efe4';ck('frozen formula',hashlib.sha256(next(Path('jan2-handoff/window').glob('native_*.md')).read_bytes()).hexdigest()==sha)
# Actual H-residues on tiny grids, exact arbitrary window counts with wraps and adversarial starts versus minimum nonzero short residue period; test small distinct axes too.
H=lambda x,y:(3*x+2*y,4*x+3*y);obs=[]
for M in [41,1681,68921]:
 for s0 in [(0,0),(1,0),(0,1),(3,-5),(9,17),(41,0),(41,41),(1681,0)]:
  s=tuple(i%M for i in s0);orb=[];cur=s
  while True:
   orb.append(cur);a,b=H(*cur);cur=(a%M,b%M)
   if cur==s:break
  per=len(orb)
  for K in (1,3,7):
   sm={(x%M,y%M) for x in range(-K,K+1) for y in range(-K,K+1) if 0<x*x+y*y<=K*K}; flags=np.array([x in sm for x in orb],int);hit=int(flags.sum());ck('short labels each appear only once per projected full orbit',hit<=len(sm));
   for T in (1,4,27,83,3*per+17):
    p=per;ext=np.tile(flags,2);pref=np.r_[0,np.cumsum(ext)];r=T%p;ws=np.arange(p);counts=(T//p)*hit+pref[ws+r]-pref[ws];ck('every possible true starting position obeys small-label interval bound',counts*p<=len(sm)*(T+p),p);ck('exact full-cycle rescan average',int(counts.sum())==T*hit);wit('arbitrary small interval may concentrate in near label',counts.max()>T*hit/p+0.5)
# True native N=41 metaplectic at zero twist and various real band times; stress coupling only for stable finite noncommuting examples. This verifies Gram algebra, not the tau-asymptotic.
n=41;i=np.arange(n);xx,yy=np.meshgrid(i,i,indexing='ij');met=np.exp(2j*np.pi*((-pow(8,-1,n)*(3*xx**2-2*xx*yy+3*yy**2))%n)/n)/np.sqrt(n);star=lambda a:a.conj().T;t=lambda a:np.trace(a)/len(a);E=np.eye(n)
for m in [52,55,56,60,61,65,66,70]:
 B=np.linalg.matrix_power(met,m);D=B-t(B)*E;mass=float(t(star(D)@D).real);near('all true physical clock center masses exact',mass,1-abs(t(B))**2);ck('true noncentral gap or scalar',mass<1e-8 or mass>=40/41-1e-8);wit('exactly scalar actual resonance',mass<1e-8);wit('noncentral in physical band',mass>0.97)
 if mass<1e-8:continue
 # One-step physical structural form e^(i eps A) M on zero twist; smooth finite stress phase so positive-lag complex entries can be resolved on this small grid.
 V=np.exp(.9j*np.cos(2*np.pi*i/n))[:,None]*met;U=E;P=[]
 for z in range(28):P.append((star(U)@D@U).ravel()/math.sqrt(n));U=V@U
 W=np.stack(P).T
 for j in (0,1,6):
  for T in (1,2,7,13):
   Q=W[:,j:j+T];G=star(Q)@Q/T;vals=np.linalg.eigvalsh(G);op=float(vals[-1]);near('exact sharp finite frame trace',np.trace(G).real,mass);ck('aligned probe yields necessity bound',op>=mass/T-1e-9);x=Q[:,0]/math.sqrt(mass);ck('first summand indeed supplies mass over length',np.linalg.norm(star(Q)@x)**2/T>=mass/T-1e-9);rr=min(2,T);ck('optimal rank fraction via native temporal Gram',sum(vals[-rr:])<=rr*op+1e-10)
   # All adaptive X at once: finite block--window estimate in Loewner norm plus explicitly bounded shifted endpoints.
   for h in (1,2,4):
    rhs=0
    for a in range(j,j+T):
     A0=W[:,a:a+h];corr=star(A0)@A0;near('Gram local diagonals true mass',np.diag(corr),mass);rhs+=1+2*sum(abs(corr[p,z]) for z in range(h) for p in range(z))
    ck('true sliding block finite worst adaptive reference',h*op<=rhs/T+h*(h-1)/T+1e-7)
# Nonperiodic transported probe across wraps: synthesize two independent matrix-valued native-form chronology closures with a fixed return time divisible by orbit length, and test (3) and frame trace on continuous times before and after the origin.
rng=np.random.default_rng(9981);n=4;L=5;m=15;Id=np.eye(n)
def unit():
 q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));return q@np.diag(np.diag(r)/abs(np.diag(r)))
M=[unit() for _ in range(L)];V=[unit() for _ in range(L)]
def path(ops,a,r):
 if r<0:return star(path(ops,a+r,-r))
 X=Id
 for j in range(a,a+r):X=ops[j%L]@X
 return X
D=[]
for a in range(L):B=path(M,a,m);D.append(B-t(B)*Id)
Ps={a:star(path(V,0,a))@D[a%L]@path(V,0,a) for a in range(-16,33)};X=unit();
for a in range(-16,19):
 for r in range(12):
  v=path(V,a,r);ml=path(M,a,r);rel=v@star(ml);bc=D[(a+r)%L];c=t(star(bc)@rel@bc@star(rel));near('continuous true chronology across positive and negative wraps',t(star(Ps[a+r])@Ps[a]),c);tau=np.exp(1j*(a+r)**2/5);near('arbitrary eigenchannel phase invisible to squared readout',abs(t(star(Ps[a])@X))**2,abs(t(star(Ps[a])@(tau*X)))**2);wit('a one-wrap reset to identity yields false probe',np.linalg.norm(Ps[a]-D[a%L])>0.3)
# TV smoothing constructive: exact double-sum as mixture of windows and change bounded by discrete total variation.
for l in (5,10,26):
 for h in range(1,9):
  raw=np.arange(1,l+1,dtype=float);raw/=raw.sum();lam={a:x for a,x in enumerate(raw)};sm={t:sum(lam.get(t-j,0.) for j in range(h))/h for t in range(-1,l+h+1)};dv=sum(abs(lam.get(t+1,0)-lam.get(t,0)) for t in range(-1,l+1));dist=sum(abs(lam.get(t,0)-sm[t]) for t in sm);ck('shifted measure L1 boundary cost',dist<=dv*(h-1)/2+1e-12);near('smeared windows normalized',sum(sm.values()),1)
for s,v in A.items():ck('adverse active '+s,v>0)
print(json.dumps({'source':sha,'counts':dict(C),'total':sum(C.values()),'negative':dict(A),'maximum_errors':pk,'scope':'Every chosen residue orbit start and genuine N=41 zero-twist cat clocks; synthetic noncommuting and TV convolution controls are identified separately. Finite tests cannot establish the native asymptotic high-chord claim.'},sort_keys=True,indent=2))
