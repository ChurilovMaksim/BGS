#!/usr/bin/env python3
"""Independent exact matrix-polynomial evaluation/interpolation and bare/flat controls."""
if not __debug__:raise SystemExit('refuses -O/-OO')
import math, json, itertools as it
from collections import Counter,defaultdict
from fractions import Fraction as Q
from random import Random
import numpy as np
import scipy.linalg as la
r=Random(469213);C=Counter()
def ck(b,key):
 if not b:raise AssertionError(key)
 C[key]+=1
def polylinear(p,k):
 a=[0]*(len(p)+1)
 for i,v in enumerate(p):a[i]-=k*v;a[i+1]+=v
 return a
def lagrange(m,h):
 # Multiply Lagrange basis by m! so every coefficient and tensor contraction is an integer.
 knots=list(range(m+1)); records=[0]+list(range(h,m+1)); W=[]
 for rec in records:
  row=[]
  for j in knots:
   p=[(-1)**(m-j)*math.comb(m,j)]
   for k in knots:
    if k!=j:p=polylinear(p,k)
   row.append(sum(p[:h]) if rec==0 else p[rec]);
   for z in knots:ck(sum(v*z**i for i,v in enumerate(p))==math.factorial(m)*int(z==j),'exact_integer_lagrange_normalization')
  W.append(row)
 return records,np.array(W,dtype=object)
for d,m,K in [(2,3,2),(2,5,3),(3,3,3),(3,4,3),(4,4,3)]:
 for rep in range(3):
  A=np.array([[3,4],[-4,3]] if d==2 else [[7,-4,-4],[-4,1,-8],[-4,-8,1]] if d==3 else [[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]],dtype=object);D={2:5,3:9,4:2}[d]
  U=[];Qph=[];hits=[]
  for j in range(m):
   perm=r.sample(range(d),d);z=[r.randrange(4) for _ in range(d)];H0=A[perm,:];U.append(H0);Qph.append(z)
   hh=np.zeros((d,d,K),dtype=np.int64)
   for x,y,z0 in it.product(range(d),range(d),range(K)):
    hh[x,y,z0]=int(((x*z0-y+j+rep)%(d+1))%3!=1) if rep==0 else int((x-y-j-rep)%d==z0%d) if rep==1 else int((x*y+y*j+z0)%3==0)
   hits.append(hh)
  hs=[1+r.randrange(m+1) for i in range(K)];rl=[lagrange(m,h) for h in hs];G=tuple(m+1 for h in hs); Ps=np.zeros(G+(d,d,2),dtype=object);I=np.eye(d,dtype=object)
  for node in it.product(*(range(s) for s in G)):
   RR=I.copy();II=0*I
   for j in range(m):
    p=0*I;q=0*I
    for a,b in it.product(range(d),repeat=2):
     weight=U[j][a,b]*math.prod(node[l] for l in range(K) if hits[j][a,b,l]);ph=Qph[j][a]
     if ph%2==0:p[a,b]=weight*(1 if ph==0 else -1)
     else:q[a,b]=weight*(1 if ph==1 else -1)
    RR,II=p@RR-q@II,p@II+q@RR
   Ps[node+(slice(None),slice(None),0)]=RR;Ps[node+(slice(None),slice(None),1)]=II
   C['independent_multivariate_node_products']+=1
  for l,(_,E) in enumerate(rl):Ps=np.moveaxis(np.tensordot(E,Ps,axes=(1,l)),0,l)
  direct=defaultdict(lambda:np.zeros((d,d,2),dtype=object))
  for path in it.product(range(d),repeat=m+1):
   p=1;ph=0;cnt=[0]*K
   for j,(b,a) in enumerate(zip(path,path[1:])):
    p*=U[j][a,b];ph=(ph+Qph[j][a])%4
    for l in range(K):cnt[l]+=int(hits[j][a,b,l])
   key=tuple(y if y>=h else 0 for y,h in zip(cnt,hs));direct[key][path[-1],path[0],ph%2]+=p*(1 if ph<2 else -1);C['open_complex_paths']+=1
  tax=math.factorial(m)**K
  for idx in it.product(*[range(len(s[0])) for s in rl]):
   key=tuple(rl[i][0][j] for i,j in enumerate(idx));ck(np.array_equal(Ps[idx],tax*direct[key]),'exact_complete_censored_operator_coefficients')
  # Pair total variation with genuinely complex amplitudes, no independent-path probabilities.
  rec={k:(np.asarray(v[:,:,0],float)+1j*np.asarray(v[:,:,1],float))/D**m for k,v in direct.items()};zero=(0,)*K;V=sum(rec.values());delta=sum(la.norm(v,2) for k,v in rec.items() if k!=zero)
  dist=sum(la.norm(np.kron(v,w.conj())-(np.kron(V,V.conj()) if k==zero and l==zero else 0),2) for k,v in rec.items() for l,w in rec.items())
  ck(dist<=4*delta+4*delta*delta+1e-10,'tensor_total_variation_contraction')
# Exact flat sharpness: all angle sums vanish or equal d by character
# orthogonality; H is Hermitian since the alternating form changes sign.
for n in (2,3,4,5,7):
 pts=list(it.product(range(n),repeat=2)); a=lambda x,y:(x[0]*y[1]-x[1]*y[0])%n
 for x,y in it.product(pts,repeat=2):
  counts=Counter((a(x,z)+a(z,y))%n for z in pts);fac=math.gcd(n,x[0]-y[0],x[1]-y[1]);expect={v:n*fac for v in range(0,n,fac)}
  ck(dict(counts)==expect and (a(x,y)+a(y,x))%n==0,'symplectic_fourier_square_character_fibres')
for n in range(2,27):
 m=n*n;dpos=(m+n)//2;dneg=(m-n)//2;j=(m+1)//(n+2);r=m-j
 big=dneg*math.comb(m,j)*(n+1)**r;small=dpos*math.comb(m,j)*(n-1)**r
 ck(big*(m+1)>=dneg*(n+2)**m,'exact_binomial_mode_lower_bound')
 if n>=4:ck(2*small<big,'no_cross_eigenspace_coefficient_cancellation')
 def coeff(k):return math.comb(m,k)*(dpos*(n-1)**(m-k)+dneg*(-n-1)**(m-k))
 if n<=12:
  tail1=sum(coeff(k) for k in range(j,m+1));tail2=sum(coeff(k) for k in range(j+1,m+1))
  ck(tail1-tail2==coeff(j) and 2*max(abs(tail1),abs(tail2))>=abs(coeff(j)),'exact_signed_adjacent_tail_obstruction')
for n in (1,2,3):
 N=41**n; T=5*N//41;s=next(i for i in range(17,N,41) if i*i%N==2);b=pow(3+2*s,-1,N)
 ck(pow(b,12*T,N)==1 and (n==1 or pow(b,T//41,N)!=1),'literal_split_bare_return')
 ck(16*(1-4*abs(Q(60,41)-Q(3,2)))**2==Q(16*35**2,41**2)>Q(8,3),'exact_same_clock_erasure_cost')
 # Relabeling the bare graph each date would spread counts: scoped negative control geometric alphabet only.
 rec=Counter(j%N for j in range(12*T));ck(max(rec.values())<12*T,'time_dependent_relabeling_caution')
print(json.dumps({'status':'PASS','finite':dict(C),'scope':'independent exact censored-record and sharpness checks, not BGS convergence'},sort_keys=True))
