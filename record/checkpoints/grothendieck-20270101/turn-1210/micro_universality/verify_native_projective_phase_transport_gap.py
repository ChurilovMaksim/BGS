#!/usr/bin/env python3
"""Finite boosted integer paths, phase transport and adverse trace-zero checks."""
if not __debug__: raise SystemExit('fail closed: run without -O/-OO')
import math, json, cmath, numpy as np
rng=np.random.default_rng(5508099)
B=((3,2),(4,3)); Bi=((3,-2),(-4,3)); I=((1,0),(0,1)); lam=3+2*math.sqrt(2)
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def powm(A,h):
 C=I
 while h:
  if h&1:C=mul(C,A)
  A=mul(A,A);h//=2
 return C
def pwr(j):return powm(B,j) if j>=0 else powm(Bi,-j)
def mv(A,x):return tuple(sum(A[i][j]*x[j] for j in range(2)) for i in range(2))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def norm(x):return max(abs(a) for a in x)
# e1=(7,0)-3 B e2+9 e2
A=[(0,1),(7,0),(2,3)]
def digits_to_anchors(d):
 a,b=d; out=[]
 for n,code in ((a,[(7,0)]+[(-2,-3)]*3+[(0,1)]*9),(b,[(0,1)])):
  sign=1 if n>=0 else -1
  for _ in range(abs(n)):out.extend([(sign*x,sign*y) for x,y in code])
 return out

def make_path(k,R):
 # spectral projections on B, using its fixed irrational eigendirections.
 Bb=np.array(B,float); Ps=(lam*np.eye(2)-Bb)/(lam-lam**-1); Pu=np.eye(2)-Ps
 s=Ps@np.array(k,float);u=Pu@np.array(k,float);M=int(math.ceil(math.log(max(2,20*R),lam)))+2
 rr=[tuple(int(round(a/lam**j)) for a in u) for j in range(M+2)]
 vv=[tuple(int(round(a/lam**j)) for a in s) for j in range(M+2)]
 assert rr[-1]==vv[-1]==(0,0)
 digs=[(sub(rr[j],mv(B,rr[j+1])),j) for j in range(M+1)]+[(sub(vv[j],mv(Bi,vv[j+1])),-j) for j in range(M+1)]+[(sub(k,add(rr[0],vv[0])),0)]
 assert max(norm(d) for d,j in digs)<=6
 path=[]
 for d,j in digs:path.extend([mv(pwr(j),a) for a in digits_to_anchors(d)])
 z=(0,0);mx=0
 for a in path:z=add(z,a);mx=max(mx,norm(z))
 assert z==k
 return path,mx

count=0; ratio=0.; size=0.
for R in (2,7,20,100,1000,10000,1000000):
 for _ in range(200):
  k=tuple(int(a) for a in rng.integers(-2*R,2*R+1,size=2));p,mx=make_path(k,R)
  ratio=max(ratio,mx/R);size=max(size,len(p)/(1+math.log(R)))
  assert mx<1000*R and len(p)<1000*(1+math.log(R));count+=1

def U(n):
 z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); q,r=np.linalg.qr(z);return q
phase_checks=0;min_slack=1.
for n in (3,7,19):
 for _ in range(1000):
  G,H,W,S,K=[U(n) for _ in range(5)]
  a=cmath.exp(2j*np.pi*rng.random());b=cmath.exp(2j*np.pi*rng.random())
  WV=S.conj().T@K@S@W
  e1=np.linalg.norm(a*W@G@W.conj().T-H,'fro')/math.sqrt(n)
  e2=np.linalg.norm(b*WV@G@WV.conj().T-H,'fro')/math.sqrt(n)
  sl=e1+e2-abs(a-b)*abs(np.trace(K)/n);min_slack=min(min_slack,float(sl));assert sl>-1e-12;phase_checks+=1
# Nearly aligned phases and unitary traces near one; stress the actual small-defect regime.
near_checks=0;near_slack=1.
for n in (3,7,19):
 for _ in range(400):
  G,W,S=[U(n) for _ in range(3)];a=cmath.exp(2j*np.pi*rng.random()); H=a*W@G@W.conj().T
  eps=10**float(rng.uniform(-7,-1)); K0=U(n);K=K0@np.diag(np.exp(1j*eps*rng.normal(size=n)))@K0.conj().T
  b=a*cmath.exp(1j*eps*float(rng.normal()));WV=S.conj().T@K@S@W
  e1=np.linalg.norm(a*W@G@W.conj().T-H,'fro')/math.sqrt(n)
  e2=np.linalg.norm(b*WV@G@WV.conj().T-H,'fro')/math.sqrt(n)
  sl=e1+e2-abs(a-b)*abs(np.trace(K)/n);near_slack=min(near_slack,float(sl));assert sl>-1e-12;near_checks+=1
# Exact near-equality adverse: bare Weyl phase-character conjugation, trace-zero anchors.
n=41;i=np.arange(n);X=np.zeros((n,n),complex);X[i,(i+1)%n]=1;Z=np.diag(np.exp(2j*np.pi*i/n));a=cmath.exp(2j*np.pi/n)
assert abs(np.trace(Z))<1e-12 and np.linalg.norm(X@Z@X.conj().T-a*Z)<1e-12
print(json.dumps({'exact_integer_paths':count,'max_partial_height_over_R':ratio,'max_path_len_over_1logR':size,'matrix_phase_transport_checks':phase_checks,'min_slack':min_slack,'near_alignment_checks':near_checks,'near_min_slack':near_slack,'trace_zero_adverse_pass':True,'scope':'finite additive/trace transport only, not actual asymptotic phase gap'},sort_keys=True,indent=2))
