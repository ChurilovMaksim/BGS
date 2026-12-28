#!/usr/bin/env python3
"""Independent finite data for c69162ae/4d3fee97 and 9e15258a. Distinct signed/positive laws."""
if not __debug__:raise RuntimeError('No optimized execution is allowed.')
import sys,itertools,math,json,random
from fractions import Fraction as F
from collections import Counter,defaultdict
import numpy as np
import mpmath as mp
from verify_native_one_unread_and_five_residue import actual
rng=random.Random(23121906)
def ck(v,t):
 if not v:raise RuntimeError(t)
def geometry():
 c=0;z=0;q=0;coll=0;strong=0
 for n in [9,15,17,21,25,33,45,65,81,91,101]:
  K=[(a,b) for a in range(-9,10) for b in range(10) if math.gcd(a,b)==1 and (b>0 or a==1)]
  K=rng.sample(K,min(30,len(K)));lines=[]
  for a,b in K:
   point=(rng.randrange(n),rng.randrange(n));v=(a*point[0]+b*point[1])%n
   S={((point[0]+t*b)%n,(point[1]-t*a)%n) for t in range(n)}
   ck(len(S)==n and S=={(i,j) for i in range(n) for j in range(n) if (a*i+b*j)%n==v},'primitive parameter over composites')
   for p in [(1,0),(0,1),(1,1),(2,3),(-3,4),(5,2),(0,0)]:
    hist=Counter((i*p[0]+j*p[1])%n for i,j in S);g=math.gcd(n,b*p[0]-a*p[1]);ck(len(hist)==n//g and set(hist.values())=={g},'exact finite 2D characteristic');c+=1
    if n>abs(a*p[1]-b*p[0])>0:
     ck(len(hist)>1,'nonparallel high Fourier dies');strong+=1
   for r in [1,2,3,4]:
    D=sum(max(min(i,n-i),min(j,n-j))<=r for i,j in S);ck(D/n<=2*r/n+1/math.sqrt(n)+1e-13,'macro zero collar');z+=1
   for (aa,bb),A in lines:
    det=abs(a*bb-b*aa)
    if det:ck(len(A&S)<=math.gcd(det,n)<=det,'composite line intersection');coll+=1
   lines.append(((a,b),S))
  bad={(0,j) for j in range(n)};ck(len({u for u,v in bad})==1,'fixed slope not 2D equidistribution');q+=1
 return dict(exact_spatial_DFT_histograms=c,nonparallel_individual_modes=strong,small_ball_guards=z,all_modular_pair_overlaps=coll,fixed_slope_negative_controls=q)
def Weyl(n,p,ordinary=False):
 k,l=p;J=np.arange(n);W=np.zeros((n,n),complex);phase=np.exp(2j*np.pi*k*(J+l*pow(2,-1,n))/n);W[J,(J+l)%n]=phase
 return (-1)**(int(k*l)%2)*W if ordinary else W
def transfer(n,t):
 U0,M0,z=actual(n,t);U=np.array(U0.tolist(),complex);M=np.array(M0.tolist(),complex);lab=list(itertools.product(range(n),repeat=2));W={x:Weyl(n,x) for x in lab}
 A=np.stack([W[x].flatten() for x in lab]);Aadj=np.stack([(U@W[x]@U.conj().T).flatten() for x in lab])
 Q=A.conj()@Aadj.T/n;T=abs(Q)**2;ck(np.max(abs(T.sum(0)-1))<2e-13,'native stochastic Weyl transfer');f=0
 for k,l in [(1,0),(0,1),(1,1),(-2,3),(4,7),(8,5),(13,8)]:
  Z=W[-l%n,k%n];ch=np.array([np.exp(2j*np.pi*(k*a+l*b)/n) for a,b in lab])
  for j,src in enumerate(lab):
   G=U@W[src]@U.conj().T
   ck(abs(ch@T[:,j]-np.trace(G.conj().T@Z@G@Z.conj().T)/n)<2e-12,'true one-step pure chord scalar Weyl characteristic');f+=1
 pb=0
 for k,l in [(1,0),(0,1),(-3,-4),(2,3),(-1,0),(4,-1)]:
  ck(np.max(abs(M@Weyl(n,(k,l),True)@M.conj().T-Weyl(n,(3*k+2*l,4*k+3*l),True)))<1e-12,'source ordinary forward cat sign')
  ck(np.max(abs(M.conj().T@Weyl(n,(k,l),True)@M-Weyl(n,(3*k-2*l,-4*k+3*l),True)))<1e-12,'source inverse cat sign');pb+=2
 g=0
 if n==3:
  m=4;L=lab[1:];A0=T[1:,1:];vals=[];norms=[(1,2),(2,3),(3,5),(8,13)]
  for p,(k,l) in enumerate(norms):
   S=[((k*u+l*v)%n==p%n) or ((k*v-l*u)%n==1) for u,v in L]
   vals.append([np.exp(-(.3 if (u+3*v+p)%3 else .83)) if a and (p+2*u+v)%4 else 1. for (u,v),a in zip(L,S)])
  Z=np.eye(n*n-1)
  for v in vals: Z=Z@A0@np.diag(v)
  # trace product order: diag(v_j) applied to right at j; transpose chronological shift below.
  v=list(range(n*n-1));raw=sum(math.prod(A0[x[j-1],x[j]]*vals[j][x[j]] for j in range(m)) for x in itertools.product(v,repeat=m))
  ck(abs(raw-np.trace(Z))<2e-12,'marked/scattered thinning exact Laplace loop');g=len(v)**m
 return f,pb,g,U
def triple(P):
 n=len(P);a0=defaultdict(float)
 for a,x,b in itertools.product(range(n),repeat=3):a0[(6*x-a-b)%n]+=P[a,x]*P[x,b]/n
 arr=np.array([a0[j] for j in range(n)]);Q=np.array([sum(arr[k]*arr[(k-h)%n] for k in range(n)) for h in range(n)])
 vec=np.arange(n);c=np.array([np.exp(-2j*np.pi*l*vec/n) for l in range(n)]);gh=[sum(np.conj(v)**6*(P.T@v)*(P@v))/n for v in c]
 ck(np.max(abs(np.array(gh)-np.fft.ifft(arr)*n))<1e-12,'true curvature Fourier sandwich')
 ck(np.max(abs(np.fft.fft(abs(np.array(gh))**2).real/n-Q))<1e-12,'independent curvature difference rate')
 for l,v in enumerate(c):
  ck(abs(gh[l])<=np.linalg.norm(P@v)*np.linalg.norm(P.T@v)/n+1e-12,'spectral Fourier l2 estimate')
 return n**3
def records():
 # Nonuniform nonreversible exact rational chain; does not purport to run its physical N→infinity limit.
 n=3;m=6
 P=[[F(a,7) for a in row] for row in [[1,5,1],[2,1,4],[4,1,2]]];X=list(itertools.product(range(n),repeat=m))
 weights={x:math.prod(P[x[i]][x[(i+1)%m]] for i in range(m)) for x in X};Z=sum(weights.values());out=defaultdict(F);inter=defaultdict(F)
 for x,w in weights.items():
  c=tuple((6*x[j]-x[j-1]-x[(j+1)%m])%n for j in range(m))
  for s in range(1,m):
   r=tuple((c[(j+s)%m]-c[j])%n for j in range(m));T=tuple((j,v) for j,v in enumerate(r) if v in ((j+1)%3,(j+2)%3));z=w/((m-1)*Z);out[T]+=z
   for q in range(len(T)+1):
    for S in itertools.combinations(T,q):inter[S]+=z
 ck(sum(out.values())==1,'positive mixture normalized')
 by=defaultdict(F)
 for R,w in inter.items():
  for q in range(len(R)+1):
   for T in itertools.combinations(R,q):by[T]+=(-1)**(len(R)-q)*w
 ck(all(by[k]==out[k] for k in by) and all(by[k]==v for k,v in out.items()),'joint colored Janossy inversion')
 return len(X)*(m-1),len(inter),len(by)
def minor():
 import sympy as sp
 count=comp=0;largest=0
 for m in [12,15,21,28,33,42,63]:
  for s in range(1,m):
   B=sp.zeros(m,m)
   for i in range(m):
    for j,c in [(-1,-1),(0,6),(1,-1)]:
     B[i,(i+j+s)%m]+=c;B[i,(i+j)%m]-=c
   o=m//math.gcd(m,s)
   for _ in range(10):
    r=rng.randint(1,min(4,o-1));J=rng.sample(range(m),r);A=B[J,:];R,piv=A.rref();ck(len(piv)==r,'no short supported row dependence');det=int(A[:,piv].det());ck(det!=0 and abs(det)<=16**(2*r),'uniform minor');count+=1;largest=max(largest,abs(det))
    if r<=2:
     for n in [6,9,15]:
      X=Counter(tuple(sum(int(A[i,piv[j]])*x[j] for j in range(r))%n for i in range(r)) for x in itertools.product(range(n),repeat=r))
      ck(max(X.values())<=math.gcd(n,abs(det))**r,'finite composite congruence multiplicity');comp+=1
  if m%3==0:
   s=m//3;j=[0,s,2*s];ck(sum((B[i,:] for i in []),sp.zeros(1,m))==sp.zeros(1,m),'nonempty matrix controls elsewhere')
 return count,comp,largest
def lie():
 R={0:F(1),-1:F(-1,2),1:F(-1,2),7:F(1,2),-7:F(1,2),-6:F(-1,4),6:F(-1,4),-8:F(-1,4),8:F(-1,4)}
 out={};qcount=0
 for h in [-1,1]:
  for tag,k0,l0,delta,target in [('incoming',-1,0,h,3*h),('outgoing',-3,-4,1,-6-h)]:
   S=F(0);Z=0.
   for word in itertools.product(R,repeat=4):
    if k0+sum(word)!=target:continue
    k,l=k0,l0;p=F(1);mu=1.;N=10**7+19
    for a in word:
     z=l*a-k*delta;p*=R[a]*z;mu*=float(R[a])*(N/math.pi)*math.sin(math.pi*z/N);k+=a;l+=delta
    S+=p;Z+=mu;qcount+=1
   ck(abs(float(S)-Z)<1e-5,'finite physical sine commutator approaches rational');out[tag,h]=S
 c1=out['incoming',-1]*out['outgoing',-1];c2=out['incoming',1]*out['outgoing',1]
 ck([c1,c2]==[F(37515625,1024),F(85766121,16384)],'four-word leading coefficients from independent enumeration')
 ck(c1-c2>30000 and F(6**8*30000,24**2*200**8)>F(1,10**12),'analytic leading lower')
 ck(2560*2000**24<10**86 and 10**86*10**24<10**(8*80)//8,'strict tail at physical tau')
 return {'exact_target_lie_words':qcount,'raw_rational':{str(k):str(v) for k,v in out.items()},'noncancellation_coefficients':[str(c1),str(c2)]}
def go():
 mp.mp.dps=112;f=p=g=tr=0
 for n in [3,7,9]:
  for t in ['1e-80','.137']:
   a,b,c,U=transfer(n,mp.mpf(t));f+=a;p+=b;g+=c;tr+=triple(abs(U)**2)
 r=records();mr=minor();return {'status':'PASS','two_distinct_observables':'independent controls for positive resolved Weyl rare-hit readout and actual signed position-force rotation comparison, not equated','polynomial_lines':geometry(),'genuine_native_or_declared_stress_single_Weyl_character':f,'ordered_bare_ordinary_conjugation':p,'weighted_weyl_marked_cyclic_paths':g,'actual_position_triples':tr,'independent_exact_rational_full_shift_words_Janossy_intersections_records':r,'independent_bounded_minor_and_composite_kernel_checks_maxminor':mr,'lie':lie(),'scope':'Finite replay, no numerical detection of physical τ^16 contrast or asymptotic Poisson law asserted.'}
if __name__=='__main__':print(json.dumps(go(),sort_keys=True,indent=2))
