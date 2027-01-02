"""Finite scalar-clock conductor, actual native Bloch deck and one-orbit strip controls."""
from collections import Counter
import json, math, hashlib
from pathlib import Path
import numpy as np
rng=np.random.default_rng(12804);c=Counter();adv=Counter();p=41
def ck(k,t,n=1):
 if not bool(np.all(t)):raise RuntimeError(k)
 c[k]+=int(n)
def eq(k,t,u):
 z,w=np.broadcast_arrays(t,u);ck(k,(z==w).all(),z.size)
def near(k,t,u):
 z,w=np.broadcast_arrays(t,u);ck(k,np.max(abs(z-w))<2e-9,z.size)
def witness(k,x):
 if bool(x):adv[k]+=1
def mm(A,B):return tuple(tuple(sum(A[i][h]*B[h][j] for h in range(2)) for j in range(2)) for i in range(2))
def pw(A,n):
 ans=((1,0),(0,1))
 while n:
  if n&1:ans=mm(ans,A)
  n//=2;A=mm(A,A)
 return ans
def mv(A,x):return tuple(sum(s*t for s,t in zip(u,x)) for u in A)
def subI(A):return ((A[0][0]-1,A[0][1]),(A[1][0],A[1][1]-1))
L=((3,-4),(-2,3));H=((3,2),(4,3));LT=((3,-2),(-4,3))
ck("exact candidate SHA",hashlib.sha256(Path("jan2-handoff/scalar/native_scalar_clocks_all_high_conductor_orbits.md").read_bytes()).hexdigest()=="3c260c021fa7a88078f5d172a2f74a9bdf1d8add2516e7714d6382d68a3d10ff")
for n in (1,2):
 N=p**n;M=5*p**(n-1)
 for m in [j*M for j in range(11,15)]:
  ck("physical band",5*N<=4*m<=7*N);LL=pw(L,m);C=subI(pw(LT,m));ck("unreduced ordinary Weyls unchanged incl parity",all(t%(2*N)==0 for r in C for t in r));(a,b),(dd,e)=C;det=a*e-b*dd;ds=abs(det)
  for w0 in ((0,0),(1,0),(0,1),(3,-7),(41,82),(N//41,-3*N//41)):
   # Exact lift, taking the canonical square; no float mod 1 on an enormous determinant.
   h=(e*w0[0]-b*w0[1],-dd*w0[0]+a*w0[1]);x=tuple((u*(1 if det>0 else -1))%ds for u in h);w=tuple(u%N for u in w0)
   for t in range(m if n==1 else 7):
    z=mv(C,x);ck("exact full returning sheet",all(s%ds==0 for s in z));eq("true integer deck equivariance on normalized sheet",tuple((s//ds)%N for s in z),w)
    q=N//math.gcd(N,*w);eq("additive conductor preserved",q,N//math.gcd(N,*w0))
    x=tuple(s%ds for s in mv(H,x));w=tuple(s%N for s in mv(H,w))
  if n==1:
   d=N;idx=np.arange(N);j,k=np.meshgrid(idx,idx,indexing='ij')
   M0=np.exp(2j*np.pi*((-pow(8,-1,N)*(3*j*j-2*j*k+3*k*k))%N)/N)/math.sqrt(N)
   def E(u):
    i,j=u;U=np.zeros((N,N),complex);U[idx,(idx-i)%N]=np.exp(2j*np.pi*(((2*idx-i)*j)%(2*N))/(2*N));return U
   for seed in ((1,0),(1,7)):
    h=(e*seed[0]-b*seed[1],-dd*seed[0]+a*seed[1]);x=tuple((u*(1 if det>0 else -1))%ds for u in h);Ax=np.eye(d,dtype=complex);x0=x
    for _ in range(m):
     t=tuple(s%ds for s in mv(H,x));v=mv(LT,t);iq=tuple((u-z)//ds for u,z in zip(v,x));ck("correct one-step deck integral",all((u-z)%ds==0 for u,z in zip(v,x)));Ax=M0@E((-iq[1],iq[0]))@Ax;x=t
    eq("exact closure of rational monodromy",x,x0);D=E((-seed[1],seed[0]));ov=np.trace(Ax@D.conj().T)/N;near("actual Gauss full monodromy equals Weyl displacement projectively",Ax,ov*D)
    witness("scalar linear return is not scalar matrix",abs(np.trace(Ax)/N)<1e-10)
    for u in ((1,0),(0,2),(-2,3),(6,-9)):
     X=E(u);v=np.exp(2j*np.pi*(sum(s*t for s,t in zip(u,seed))%N)/N);near("ordinary midpoint all phases matched",Ax@X@Ax.conj().T,v*X)
rows=[]
for s in (1,2,3,4):
 q=p**s;root=next(j for j in range(1,p) if j*j%p==2)
 for g in range(2,s+1):root=next(root+j*p**(g-1) for j in range(p) if (root+j*p**(g-1))**2%p**g==2)
 lam=(3+2*root)%q;period=5*(q//p);xs=np.empty(period,dtype=np.int64);invs=np.empty_like(xs)
 x=y=1;il=pow(lam,-1,q)
 for j in range(period):xs[j]=x;invs[j]=y;x=x*lam%q;y=y*il%q
 eq("complete projected subgroup period",len(set(xs)),period);eq("inverse and subgroup mod p^s",xs*invs%q,1)
 for A,B in [(1,0),(0,1),(1,1),(1,41),(41,1),(3,-7),(1,42),(1,-1)]:
  yy=(A*xs+B*invs)%q
  for J in [1,2]:
   if s<=J:continue
   n=p**J; crit=(A*(xs%n)**2-B)%n==0;ck("removed critical mass quota subgrp",crit.sum()<=16*period/n+2)
   # Count per class/output even at near-critical Ω. Bounds on number of distinct preimages per regular class.
   tie=((xs[~crit]%n)*q+yy[~crit]);_,cnt=np.unique(tie,return_counts=True);ck("regular J-class uniform fiber multiplicity",cnt.max(initial=0)<=p**(J-1))
   witness("quadratic critical variable cannot be treated bijectively",np.max(np.bincount(yy,minlength=q))>2 and np.any(crit))
   ix=rng.integers(period,size=500);iy=rng.integers(period,size=500)
   eq("unit rational difference identity exact",((yy[ix]-yy[iy])*xs[ix]%q)*xs[iy]%q,((xs[ix]-xs[iy])*((A*xs[ix]*xs[iy]-B)%q))%q)
  thick=float(np.mean(np.minimum(yy,q-yy)<q*.02));rows.append((s,A,B,round(thick,9)))
  witness("isotropic choices not covered by nonzero fixed conic",A*B==0 and len(np.unique(yy))==period)
for k in ("scalar linear return is not scalar matrix","quadratic critical variable cannot be treated bijectively","isotropic choices not covered by nonzero fixed conic"):ck("negative control "+k,adv[k]>0)
print(json.dumps({"total":sum(c.values()),"checks":dict(c),"adverse":dict(adv),"sample_strip_fractions":rows,"scope":"Finite exact arithmetic on the literal scalar-clock Pell tower and actual N=41 projective Gauss monodromy; not a numerical proof of asymptotic process fidelity."},sort_keys=True,indent=2))
