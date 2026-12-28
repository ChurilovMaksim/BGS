#!/usr/bin/env python3
"""Independent standalone finite checks only for polynomial native Weyl line Poisson 9e15258a."""
if not __debug__:raise RuntimeError('No optimized execution is allowed.')
import sys,itertools,math,json,random
from fractions import Fraction as F
from collections import Counter,defaultdict
import numpy as np
import mpmath as mp
def chk(x,msg):
 if not x: raise RuntimeError(str(msg))
def actual(n,t):
 z=lambda k:mp.exp(2j*mp.pi*(int(k)%n)/n)
 C=defaultdict(lambda:mp.mpf('0'))
 R={0:1,7:-mp.mpf('.5'),-7:-mp.mpf('.5')}
 row=defaultdict(lambda:mp.mpf('0'))
 for k,ck in R.items():
  for j,cc in [(0,1),(-1,mp.mpf('.5')),(1,mp.mpf('.5'))]:row[k+j]+=ck*cc
 C[7,0]+=mp.mpf('.5');C[-7,0]+=mp.mpf('.5');C[0,0]-=mp.mpf('.1')
 for k,v in row.items():
  C[k,0]+=v/10;C[k+1,0]+=v/(200j);C[k-1,0]-=v/(200j)
  C[k,1]+=v*(-3-4j)/(5*200);C[k,-1]+=v*(-3+4j)/(5*200)
 A=mp.matrix(n);M=mp.matrix(n);ih=pow(2,-1,n);i8=pow(8,-1,n)
 for (k,l),v in C.items():
  for u in range(n):A[u,(u+l)%n]+=v*z(k*(u+ih*l))
 for u in range(n):
  for v in range(n):M[u,v]=z(-i8*(3*u*u-2*u*v+3*v*v))/mp.sqrt(n)
 chk(mp.norm(A-A.H)<mp.mpf('2e-103'),'unitary Hamiltonian')
 U=mp.expm(1j*n*t*A)*M;chk(mp.norm(U.H*U-mp.eye(n))<mp.mpf('3e-103'),'true unitary')
 return U,M,z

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

def go():
 mp.mp.dps=112;f=p=g=0
 for n in [3,7,9]:
  for t in ['1e-80','.137']:
   a,b,c,_=transfer(n,mp.mpf(t));f+=a;p+=b;g+=c
 return {'status':'PASS','reviewed_source_sha256':'9e15258aa5b347de3886a029e3683f276003ff4d452335e8b6875257135d5b03','actual_or_declared_stress_single_Weyl_character':f,'ordered_bare_ordinary_conjugation':p,'weighted_weyl_marked_cyclic_paths':g,'polynomial_lines':geometry(),'scope':'Finite algebra, geometry, exact native matrix and declared stress input. Neither an asymptotic numerical proof nor a signed pin test.'}
if __name__=='__main__':print(json.dumps(go(),sort_keys=True,indent=2))
