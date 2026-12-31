#!/usr/bin/env python3
if not __debug__: raise RuntimeError('Assertions required; -O and -OO are refused.')
from itertools import product
import numpy as np
import scipy.linalg as la
from scipy.integrate import quad
from scipy.special import ndtr
import math,json
rng=np.random.default_rng(32857181)
def pairs(rem):
 if not rem: yield ();return
 for j in range(1,len(rem)):
  for p in pairs(rem[1:j]+rem[j+1:]):yield ((rem[0],rem[j]),)+p
def wc(ls):
 d=sum(ls);gamma=[];ids=[]
 for i,n in enumerate(ls):
  a=len(gamma);gamma.extend([a+(j+1)%n for j in range(n)]);ids.extend([i]*n)
 counts={};nall=0
 for pp in pairs(tuple(range(d))):
  conn={0};nall+=1
  for _ in ls:
   for a,b in pp:
    if ids[a] in conn or ids[b] in conn:conn.update([ids[a],ids[b]])
  if len(conn)!=len(ls):continue
  pi=[0]*d
  for a,b in pp:pi[a]=b;pi[b]=a
  perm=[gamma[pi[j]] for j in range(d)];done=set();cc=0
  for j in range(d):
   if j not in done:
    cc+=1
    while j not in done:done.add(j);j=perm[j]
  exp=cc-d//2;assert exp<=2-len(ls);counts[exp]=counts.get(exp,0)+1
 return counts,nall
w={};nt=0
for ls in [(2,2),(2,4),(4,4),(2,2,2),(2,2,4),(2,4,4),(2,2,2,2),(2,2,2,4)]:
 c,j=wc(ls);nt+=j;w[str(ls)]=c
assert w['(2, 2)']=={0:2} and w['(2, 4)']=={0:8,-2:4} and w['(4, 4)']=={0:36,-2:60}
err=0.;nq=0
normal=lambda x: math.exp(-x*x/2)/math.sqrt(2*math.pi)
for k,h in product([.003,.015,.1,.4,.8],[-1.3,0,.4,1.8]):
 for h1 in [h,-20*k, -20*k+.03]:
  a=-10*math.sqrt(2)*k;b=h1/math.sqrt(2);c=-2*k;v=(a*a+c*c-b*b)/2
  def integrand(x):
   y=(v-(a-b)*x)/c
   return normal(x-a)*ndtr(y-c)-normal(x-b)*ndtr(y)
  # Include the steep threshold region near its known x-intercept in the quadrature breakpoints.
  br=[-40.,40.]
  if abs(a-b)>1e-14:
   x0=v/(a-b);width=abs(c/(a-b))
   br+= [z for z in [x0-6*width,x0,x0+6*width] if -40<z<40]
  br=sorted(br);q=sum(quad(integrand,l,r,epsabs=1e-13,limit=120)[0] for l,r in zip(br,br[1:]));ce=2*ndtr(math.hypot(a-b,c)/2)-1
  err=max(err,abs(q-ce));assert abs(q-ce)<2e-10;nq+=1
# Matrix coproduct: exact Haar twirl for fundamental SU(3) tensor and all conjugate patterns.
d=3;Id=np.eye(d);I=np.eye(d*d);swap=np.zeros_like(I)
for i,j in product(range(d),repeat=2):swap[j*d+i,i*d+j]=1
maxlift=maxcyc=maxward=0.;fails=ct=0
for r in [.031,.054,.096,.147]:
 def unit():
  A=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));H=(A+A.conj().T)/2;return la.expm(1j*r*H/la.norm(H,2))
 U,V=unit(),unit();C=U@V@U.conj().T@V.conj().T;h=la.norm(C-Id,2);D=la.logm(C)/1j
 def fw(k):return np.linalg.matrix_power(U,k[0])@np.linalg.matrix_power(V,k[1])
 for s1,s2 in product([1,-1],repeat=2):
  s=lambda A,sign: A if sign==1 else A.conj()
  kron=np.kron;rho=lambda A:kron(s(A,s1),s(A,s2));diag=Id.reshape(-1,order='C');P=(I+swap)/2 if s1==s2 else np.outer(diag,diag)/d;Q=I-P
  E=lambda X: (np.trace(P@X)/np.trace(P))*P+(np.trace(Q@X)/np.trace(Q))*Q
  # Nontrivial multiplicity factor 2, no dephasing of its matrix entries.
  def E2(X):return np.block([[E(X[i*d*d:(i+1)*d*d,j*d*d:(j+1)*d*d]) for j in range(2)] for i in range(2)])
  A=rho(U)@rho(V).conj().T;Y=rng.normal(size=(2*d*d,2*d*d))+1j*rng.normal(size=(2*d*d,2*d*d));a2=kron(np.eye(2),A)
  z=la.norm(E2(a2@Y)-E2(Y@a2),2);assert z<1e-13;maxcyc=max(maxcyc,z)
  Z=Y[:d*d,:d*d];one=kron(s(U,s1),Id);Ycc=E(one@Z@one.conj().T)-E(Z);fails+=la.norm(Ycc,2)>1e-7
  local=[s1*kron(s(D,s1),Id),s2*kron(Id,s(D,s2))]
  for k,l in [((1,2),(-2,1)),((-3,2),(2,4)),((2,0),(0,1)),((3,-3),(1,-1)),((0,0),(-2,1))]:
   X=kron(s(fw(k),s1),s(fw(l),s2));m=1+max(abs(n) for n in k+l);G=fw((k[0]+l[0],k[1]-l[1]));gg=rho(G)
   for j,L in enumerate(local):
    g1=kron(s(G,s1),Id) if j==0 else kron(Id,s(G,s2));z=la.norm(g1@L@g1.conj().T-gg@L@gg.conj().T,2);assert z<1e-13;maxlift=max(maxlift,z)
    z=la.norm(E(gg@L@gg.conj().T@X)-E(L@gg.conj().T@X@gg),2);assert z<1e-13;maxcyc=max(maxcyc,z)
   T=[E(g@X) for g in local]
   for i in range(2):
    z=la.norm(k[i]*T[0]+l[i]*T[1],2)/(m**3*h*h);maxward=max(maxward,z);assert z<4;ct+=1
assert fails==16
print(json.dumps({'critical':{'orientable_pairings_enumerated':nt,'connected_exponent_counts':w,'normal_halfspace_comparisons':nq,'max_quadrature_error':float('%.5g'%err)},'collective':{'signed_ward_tests':ct,'max_ward_over_M3h2':float('%.7g'%maxward),'max_localized_lift_error':float('%.5g'%maxlift),'max_cyclicity_error_including_multiplicity_two':float('%.5g'%maxcyc),'false_independent_gate_cyclicity_countercontrols':int(fails)}},sort_keys=True,indent=2))
