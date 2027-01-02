"""Finite native bare dynamics, exact compressed calendars and coupled cycle controls; not a proof of W6. """
from collections import Counter
import itertools,random,json,math
from fractions import Fraction as Q
r=random.Random(921457);cnt=Counter()
def ranks(order):return {j:a for a,j in enumerate(order)}
def prefix(order,x):
 p=[0]*len(order);s=0
 for i in order:p[i]=s;s+=x[i]
 return p
def succ(order):return {i:order[(h+1)%len(order)] for h,i in enumerate(order)}
def cycles(pi):
 seen=set();cycles=[]
 for j in pi:
  if j in seen:continue
  cyc=[];u=j
  while u not in seen:seen.add(u);cyc.append(u);u=pi[u]
  assert u==j;cycles.append(cyc)
 return cycles
for k in range(3,10):
 sig=list(range(k));ss=succ(sig)
 for sample in range(290):
  tau=[0]+r.sample(sig[1:],k-1);tt=succ(tau)
  pi={tt[i]:ss[i] for i in sig}; cs=cycles(pi)
  x=[r.randint(-2,3) for _ in sig] if sample%4 else [0]*k
  y=x.copy();r.shuffle(y)
  for _ in range(k//2 if sample%4 else 0):
   a,b=r.sample(sig,2);y[a]-=1;y[b]+=1
  z=[r.randrange(3) for _ in sig];n=-sum(x)
  px=prefix(sig,x);py=prefix(tau,y);A=[py[i]-px[i] for i in sig];c=[ranks(tau)[i]-i for i in sig]
  e={tt[i]:x[i]-y[i] for i in sig};o={tt[i]:z[i]-x[i] for i in sig}
  assert sum(e.values())==0 and set(pi)==set(pi.values())
  remaining=True
  for l in (251,252,304):
   m=k*l-n;u=[l+p for p in x];v=[l+p for p in y];s=prefix(sig,u);b=prefix(tau,v)
   a=[(b[i]-s[i])%m for i in sig]
   for i,j in itertools.combinations(sig,2):
    hits=[t for t in range(-2,3) if c[i]-c[j]==t*k and A[i]-A[j]+t*n==0]
    assert (a[i]==a[j])==bool(hits);cnt['exact_compressed_lag_pair_guards']+=1
    if hits and hits[0]:cnt['nonzero_wrap_collisions']+=1
   actual=len(set(a))==k
   if l==251:remaining=actual
   else:assert remaining==actual
   if actual:
    for j in sig:
     if pi[j]==j:assert e[j]!=0;cnt['singleton_nonzero_slips']+=1
    assert all(l+z[i]-u[i]==o[tt[i]] for i in sig)
   else:cnt['repeated_lag_adverse']+=1
   # Two arbitrary absolute clock origins cause a common lag displacement only.
   ds,dt=r.randrange(m),r.randrange(m)
   assert [((b[i]+dt)%m-(s[i]+ds)%m)%m for i in sig]==[(q+dt-ds)%m for q in a]
   # There are k, not k!, ways to relabel an unlabelled k-set back into fixed source order.
   assert sum(all((ren[(i+1)%k]-ren[i])%k==1 for i in sig) for ren in [sig[j:]+sig[:j] for j in sig])==k
   cnt['genuine_compressed_calendars']+=1
# Exact scalar line contraction of genuinely two-argument kernels, independently of chart frames.
for k in range(3,8):
 sig=list(range(k));ss=succ(sig)
 for case in range(13):
  tau=[0]+r.sample(sig[1:],k-1);tt=succ(tau);pi={tt[i]:ss[i] for i in sig};cs=cycles(pi)
  W=(1,2,3);q=3
  K=[[[r.randint(-3,4) for _ in range(q)] for _ in range(q)] for _ in sig]
  A=[[r.randrange(13) for _ in range(q)] for j in sig]
  total=0
  for Pt in itertools.product(range(q),repeat=k):
   val=math.prod(K[j][Pt[j]][Pt[pi[j]]] *W[Pt[j]] for j in sig);total+=val
   theta=[(A[pi[j]][Pt[pi[j]]]-A[j][Pt[j]])%13 for j in sig]
   assert all(sum(theta[j] for j in cyc)%13==0 for cyc in cs);cnt['cycle_frame_cancellations']+=1
  prod=1
  for cyc in cs:
   vals=0
   for pt in itertools.product(range(q),repeat=len(cyc)):
    pj=dict(zip(cyc,pt));vals+=math.prod(K[j][pj[j]][pj[pi[j]]]*W[pj[j]] for j in cyc)
   prod*=vals
  assert prod==total;cnt['exact_joint_to_cycle_products']+=1
  independent=math.prod(sum(K[j][x][y]*W[x]*W[y] for x in range(q) for y in range(q)) for j in sig)
  cnt['false_independent_edge_adverse']+=int(independent!=total*sum(W)**k)
# Original hyperbolic linear matrix, actual character tests at all k separated chronological windows.
L=(3,-4,-2,3);I=(1,0,0,1)
def mm(A,B):return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
P=[I]
for j in range(608):P.append(mm(P[-1],L))
for k in range(3,9):
 for m in (111,201,307,513,603):
  assert m//(2*k)>=5
  g=2**max(1,m//(12*k));a,b,c,d=P[m];a-=1;d-=1;det=a*d-b*c
  for rep in range(88):
   pos=[j*m//k+r.randrange(-2,3) for j in range(k)];pos=[x-pos[0] for x in pos]
   freq=[(r.randrange(-g,g),r.randrange(-g,g)) for _ in range(k)] if rep%9 else [(0,0)]*k
   xy=[0,0]
   for p,(u,v) in zip(pos,freq):
    A,B,C,D=P[p];xy[0]+=A*u+C*v;xy[1]+=B*u+D*v
   X,Y=xy;hit=((d*X-c*Y)%det==0 and (-b*X+a*Y)%det==0)
   assert hit==all(f==(0,0) for f in freq);cnt['true_native_k_window_character_tests']+=1
# Exact scalar cocycle for either sign of rail time mismatch.
for _ in range(3000):
 m=r.randrange(9,201);i=r.randrange(m);v=r.randrange(2,m-2);e=r.randrange(-v+1,m-v);u=v+e
 f=[r.randrange(-100,101) for _ in range(m)]
 def Sm(i,a):
  return sum(f[j%m] for j in range(i,i+a)) if a>=0 else -sum(f[j%m] for j in range(i+a,i))
 assert Sm(i,u)-Sm(i,v)==Sm(i+v,e);cnt['both_signed_short_log_rail_identities']+=1
 cnt['reversed_short_sign_wrong']+=int(Sm(i+v,e)!=0)
print(json.dumps(dict(sorted(cnt.items())),indent=2))
