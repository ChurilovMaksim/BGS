"""Exact finite controls for calendar decoding / two-probe variances; not native asymptotics."""
from fractions import Fraction as F
from itertools import product
from collections import Counter,defaultdict
from random import Random
from math import gcd,lcm
import json
C=Counter()
def check(v,k):
 if not v:raise ArithmeticError(k)
 C[k]+=1
rng=Random(19131914)
# independent totient sieve then divisor cumulative identity, including
# deliberately highly-composite periods and whole contiguous growing calendars.
M=10000;phi=list(range(M+1))
for p in range(2,M+1):
 if phi[p]==p:
  for j in range(p,M+1,p):phi[j]-=phi[j]//p
div=[[] for _ in range(M+1)]
for d in range(1,M+1):
 for m in range(d,M+1,d):div[m].append(d)
for m in [1,2,41,41**2,360,720,840,2520,5040,7560,9240]+rng.sample(range(1,M+1),300):
 check(sum(phi[d] for d in div[m])==m,"totient_partition")
 for W in [1,7,19,101,257]:
  exact=sum(gcd(m,h) for h in range(1,W+1))
  bound=sum(phi[d]*(W//d) for d in div[m])
  check(exact==bound<=W*len(div[m]),"calendar_divisor_sum")
  dates=[m+h for h in range(-W,W+1) if h and m+h>0]
  sub=rng.sample(dates,min(len(dates),rng.randrange(1,25)))
  check(sum(gcd(m,n) for n in sub)<=2*bound,"distinct_subcalendar")
# Exact finite cyclic pushforward/complex decoder on correlated offset fibres.
# p unnormalized |a|²; E and residual normalized only at end (no irrationality).
def ca(a,b):return(a[0]+b[0],a[1]+b[1])
def cm(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def norm(a):return a[0]**2+a[1]**2
for _ in range(300):
 s=rng.randrange(2,5);q=rng.randrange(2,20)
 ns=[rng.randrange(2,5) for _ in range(s)]
 # integer amplitude magnitudes and exact phases from {±1,±i}
 phase=[(1,0),(-1,0),(0,1),(0,-1)]
 fs=[[tuple(c*rng.randint(0,4) for c in rng.choice(phase)) for i in range(n)] for n in ns]
 if any(not any(norm(a) for a in f) for f in fs):continue
 cs=[rng.randrange(1,q) for _ in ns]
 bucket=defaultdict(list)
 for xs in product(*[range(n) for n in ns]):
  a=(1,0)
  for j,x in enumerate(xs):a=cm(a,fs[j][x])
  bucket[sum(c*x for c,x in zip(cs,xs))%q].append((xs,a))
 tot=sum(norm(a) for v in bucket.values() for _,a in v)
 E=0;loss=0;residual=0;R0={};pushed={};decoded={}
 for eta,v in bucket.items():
  d,a=max(v,key=lambda x:norm(x[1]));others=[(x,b) for x,b in v if x!=d]
  sqrt=lambda a:abs(a[0])+abs(a[1]) # at most one component nonzero
  mass=sum(norm(b) for _,b in v)
  co=sum(sqrt(a)*sqrt(b) for _,b in others)
  off=sum(sqrt(b)*sqrt(c) for (x,b),(y,c) in product(others,repeat=2) if x!=y)
  e=2*co+off
  check(sum(norm(b) for _,b in others)<=co,"decoder_maximum_loss")
  accum=(0,0)
  for _,b in others:accum=ca(accum,b)
  check(norm(accum)<=sum(norm(b) for _,b in others)+off<=e,"decoder_complex_phase_error")
  E+=e;loss+=sum(norm(b) for _,b in others);residual+=norm(accum)
  R0[eta]=norm(ca(a,accum));pushed[eta]=mass;decoded[eta]=d
 check(2*loss<=E and residual<=E,"decoder_global_budget")
 ztot=sum(R0.values())
 if not ztot:continue
 R={eta:F(v,ztot) for eta,v in R0.items()}
 p={eta:F(v,tot) for eta,v in pushed.items()}
 check(sum(abs(R[k]-p[k]) for k in R)<=2*F(E,tot),"intensity_tv")
 dR={decoded[k]:v for k,v in R.items()}
 P={x:F(norm(a),tot) for v in bucket.values() for x,a in v}
 check(sum(abs(dR.get(k,0)-P[k]) for k in P)<=3*F(E,tot),"decoded_tv")
 # Exact relative-probability bad-set transfer including new support points.
 bad=[k for k in P if abs(dR.get(k,0)-P[k])>P[k]/2]
 D=sum(abs(dR.get(k,0)-P[k]) for k in P)
 check(sum(P[k] for k in bad)<=2*D and sum(dR.get(k,0) for k in bad)<=3*D,"information_bad_set")
# Exact positive product conditioning for dependent finite Bernoulli laws
# bounded conditionally on all others. Every law integer cell weights.
for s in range(2,7):
 cells=list(product([0,1],repeat=s))
 for _ in range(20):
  ws={z:rng.randrange(1,20) for z in cells};Z=sum(ws.values())
  cap=F(0)
  for j in range(s):
   for z in cells:
    if z[j]:continue
    one=z[:j]+(1,)+z[j+1:]
    cap=max(cap,F(ws[one],ws[z]+ws[one]))
  for v in [F(2),F(3),F(7,4)]:
   mg=sum(F(ws[z],Z)*v**sum(z) for z in cells)
   check(mg<=(1+cap*(v-1))**s,"conditional_mgf_dependence")
# Two-probe variance exact independent enumeration with rational orthogonal V.
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def matmul(A,B):return [[dot(a,b) for b in zip(*B)] for a in A]
def transpose(A):return list(zip(*A))
def tr(A):return sum(A[i][i] for i in range(len(A)))
def quad(x,A,y):return sum(x[i]*A[i][j]*y[j] for i in range(len(x)) for j in range(len(y)))
def identity(d):return [[F(i==j) for j in range(d)]for i in range(d)]
def refl(v):
 d=len(v);D=dot(v,v);return [[F(i==j)-2*F(v[i]*v[j],D) for j in range(d)] for i in range(d)]
for d in [2,3,4]:
 for _ in range(4):
  V=matmul(refl([rng.randrange(1,6) for i in range(d)]),refl([rng.randrange(1,6) for i in range(d)]))
  states=Counter()
  for z in product([(1,0),(-1,0),(0,1),(0,-1)],repeat=d):
   xs=tuple(sum((sum(V[i][j]*z[i][k] for i in range(d)))**2 for k in [0,1]) for j in range(d))
   states[xs]+=1
  count=4**d
  B=[[x*x for x in row] for row in V]
  BtB=matmul(transpose(B),B)
  cov=[[F(i==j)-BtB[i][j] for j in range(d)]for i in range(d)]
  for i,j in product(range(d),repeat=2):
   check(sum(F(n,count)*(x[i]-1)*(x[j]-1) for x,n in states.items())==cov[i][j],"phase_covariance_exact")
  # signed symmetric Gram and indefinite kernel, not just nonnegative matrices.
  for mode in [0,1]:
   A=[[F(rng.randrange(-3,4)) for j in range(d)]for i in range(d)]
   H=matmul(A,transpose(A)) if mode==0 else [[A[i][j]+A[j][i] for j in range(d)]for i in range(d)]
   ones=[F(1)]*d;E=quad(ones,H,ones)/d**2
   values=Counter()
   for x,n in states.items():
    for y,m in states.items():values[quad(x,H,y)/d**2]+=n*m
   mean=sum(F(n,count**2)*v for v,n in values.items())
   var=sum(F(n,count**2)*(v-E)**2 for v,n in values.items())
   h1=[dot(row,ones) for row in H]
   formula=(2*quad(h1,cov,h1)+tr(matmul(matmul(matmul(H,cov),H),cov)))/d**4
   check(mean==E,"two_probe_unbiased")
   check(var==formula,"two_probe_variance_exact")
   check(var<=(2*dot(h1,h1)+sum(x*x for row in H for x in row))/d**4,"variance_general_cap")
# Exact discrete Abel positivity/row inequality for rational entrywise-positive Gram.
for d in range(2,15):
 for _ in range(5):
  # equal diagonals via rational vector permutations.
  base=[F(1),F(2),F(3)]
  A=[rng.sample(base,3) for i in range(d)]
  K=matmul(A,transpose(A));diag=K[0][0];R=[sum(row) for row in K];total=sum(R)
  check(all(r*r<=diag*total for r in R),"positive_abel_row_squared")
  check(sum(r*r for r in R)**2<=diag*total**3,"positive_abel_row_sum")
  check(sum(x*x for row in K for x in row)<=diag*total,"positive_abel_hs")
# Exact canonical weight weak-derivative variation 512 and discrete differences.
def w(t):return 16*max(F(0),1-4*abs(t-F(3,2)))**2
for N in list(range(2,130))+[1681]:
 fs=[w(F(i,N)) for i in range(2*N+3)]
 check(sum(abs(fs[i+1]-2*fs[i]+fs[i-1]) for i in range(1,len(fs)-1))<=F(512,N),"canonical_second_difference")
 # actual weight sum estimate and exact vanishing outside support
 check(sum(fs)<=16*(N//2+2),"canonical_weight_sum")
print(json.dumps(dict(sorted(C.items())),indent=2));print("PASS exact finite controls, no fixed-pin native spectral evaluation.")
