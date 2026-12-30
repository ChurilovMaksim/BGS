#!/usr/bin/env python3
"""Independent exact pulse hitting/charge/group tests and finite spectral-shift controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import os,itertools,math,json
from collections import Counter,defaultdict
from fractions import Fraction as F
if not __debug__ or os.environ.get("PYTHONOPTIMIZE","") not in ("","0"):raise RuntimeError("fail closed")
import numpy as np
from scipy import linalg
def ck(x):
    if not x:raise ArithmeticError("independent central-fiber verification failed")
zero=(0,0);one=(1,0);iu=[one,(0,1),(-1,0),(0,-1)]
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def cn(a):return a[0],-a[1]
def add(a,b):return a[0]+b[0],a[1]+b[1]
def sub(a,b):return a[0]-b[0],a[1]-b[1]
C=Counter();rgen=np.random.default_rng(90743)
# Literal doubled-state structure of an exact noncommuting Gaussian-rational unitary, not the native map.
N=3;G=[[7,-4,-4],[-4,1,-8],[-4,-8,1]];U=[[mul((G[i][j],0),iu[(i+2*j)%4]) for j in range(N)] for i in range(N)]
for i in range(N):
 for j in range(N):
    accum=zero
    for b in range(N):accum=add(accum,mul(U[i][b],cn(U[j][b])))
    ck(accum==((81,0) if i==j else zero))
q=9;co=[0,2,5];labels=[3,0,1,1,3,2,0,0,1];B={1,4,8};charge=[co[z//N]-co[z%N] for z in range(q)]
K=[[mul(U[i//N][j//N],cn(U[i%N][j%N])) for j in range(q)] for i in range(q)]
def cyc(D,m):
    S=dict();tab=Counter();hitCount=0
    for w in itertools.product(range(q),repeat=m):
        visits=sum(j in B for j in w);C["all_exact_gaussian_doubled_rooted_words"]+=1
        if not visits:continue
        z=one
        for pos,j in enumerate(w):z=mul(z,D[j][w[pos-1]])
        h=(sum(charge[j] for j in w),sum(labels[j] for j in w)%4,visits)
        S[h]=add(S.get(h,zero),z)
    return {k:x for k,x in S.items() if x!=zero}
def trunc(D,m,exclude):
   S={}
   for start in range(q):
    if exclude and start in B:continue
    V={(start,0,0,0):one}
    for l in range(m):
      Q={}
      for (prev,x,y,h),v in V.items():
       for nxt in ((start,) if l==m-1 else range(q)):
        if exclude and nxt in B:continue
        n=(nxt,x+charge[nxt],(y+labels[nxt])%4,h+(nxt in B));Q[n]=add(Q.get(n,zero),mul(D[nxt][prev],v))
      V=Q
    for (_,x,y,h),v in V.items():S[x,y,h]=add(S.get((x,y,h),zero),v)
   return S
S={}; changes=0
for m in (4,5):
    raw=cyc(K,m);all0=trunc(K,m,False);avoid=trunc(K,m,True)
    rest={k:sub(all0.get(k,zero),avoid.get(k,zero)) for k in set(all0)|set(avoid)}
    ck(raw=={k:v for k,v in rest.items() if v!=zero})
    S[m]=raw;C["exact_dp_complement_histogram_atoms"]+=len(raw)
    for k in range(4):
     for t in range(4):
      d=[[mul(iu[(k*labels[i]+t*charge[i])%4],K[i][j]) for j in range(q)] for i in range(q)]
      def trpow(H):
       a=H
       for _ in range(m-1):
        b=[[zero]*q for i in range(q)]
        for i,j,z in itertools.product(range(q),repeat=3):b[i][j]=add(b[i][j],mul(a[i][z],H[z][j]))
        a=b
       out=zero
       for j in range(q):out=add(out,a[j][j])
       return out
      exact=sub(trpow(d),trpow([([zero]*q if i in B else row) for i,row in enumerate(d)]));col=zero
      for (v,g,h),b in raw.items():col=add(col,mul(iu[(k*g+t*v)%4],b))
      ck(exact==col);C["exact_nonseparable_twist_trace_minus_avoid"]+=1
# Exact cyclic-group Parseval, including jumps where m divides the raw target differently.
for center in (F(0),F(1),F(1,2),F(-2,5)):
 for delt in (F(1,2),F(1,16),F(1,10000),None):
  scores={}
  for m,R in S.items():
   for (v,g,visits),(x,y) in R.items():
    u=F(v,m)-center
    gate=F(u==0) if delt is None else max(F(0),1-(u/delt)**2)**4
    wt=16*(1-4*abs(F(m,N)-F(3,2)))**2*gate/(N*N*81**m)
    scores[m,g]=add(scores.get((m,g),zero),(wt*x,wt*y))
  for clock in range(4):
   vals=[]
   for g in range(4):
    z=zero
    for m in S:z=add(z,mul(scores.get((m,g),zero),iu[clock*m%4]))
    vals.append(z)
   tr=[]
   for l in range(4):
    z=zero
    for g,v in enumerate(vals):z=add(z,mul(iu[l*g%4],v))
    tr.append(z)
   norm=lambda z:z[0]**2+z[1]**2
   ck(4*sum(map(norm,vals))==sum(map(norm,tr)));C["exact_group_parseval_at_clock_after_real_empirical_gate"]+=1
  for x in (4/3,5/3):
   for v in (.11,.52):
    for diff in (-3,1,7):
     m=int(round(x*N));den=float(delt or F(1,1000));w=complex(np.exp(1j*x*v*(diff/m-float(center))/den));a=complex(np.exp(1j*v*diff/(N*den))*np.exp(-1j*m*v*float(center)/(N*den)))
     ck(abs(w-a)<2e-12);C["arbitrary_center_empirical_phase_clock_dilation_controls"]+=1
# Unitary rank spectral shift incl noncoordinate P, moving cumulative cuts, exact discrete z extraction via m+1 roots.
for n in (7,11,16):
 for r in (1,2,4):
  for it in range(4):
   W=np.linalg.qr(rgen.normal(size=(n,n))+1j*rgen.normal(size=(n,n)))[0];X=np.linalg.qr(rgen.normal(size=(n,n))+1j*rgen.normal(size=(n,n)))[0]
   P=X[:,:r]@X[:,:r].conj().T;Q=np.eye(n)-P;t=np.exp(1j*rgen.random()*5);Z=(Q+t*P)@W
   e=np.linalg.eigvals(W);v=np.linalg.eigvals(Z)
   for cut in 2*np.pi*rgen.random(6):
    a=np.sort(np.angle(e*np.exp(-1j*cut))%(2*np.pi));b=np.sort(np.angle(v*np.exp(-1j*cut))%(2*np.pi))
    d=np.r_[a,b]+1e-10
    ck(max(abs(np.searchsorted(a,d)-np.searchsorted(b,d)))<=r);C["arbitrary_cut_unitary_rank_count_interlacing"]+=1
   for m in (6,9,13):
    got=sum(np.trace(np.linalg.matrix_power((Q+np.exp(2j*np.pi*j/(m+1))*P)@W,m)) for j in range(m+1))/(m+1)
    ck(abs(got-np.trace(np.linalg.matrix_power(Q@W,m)))<5e-14);C["moving_noncoordinate_port_constant_coefficient_deletions"]+=1
# Analytic f=xw sampled second differences bound: exact clean BV contribution.
def f(x):return x*16*max(F(0),1-4*abs(x-F(3,2)))**2
# jumps at endpoints zero; central jump 384. Integral of |f''|; additional 384 by monotone sided variation or coarse bound.
for n in range(4,180):
    d2=sum(abs(f(F(j+2,n))-2*f(F(j+1,n))+f(F(j,n))) for j in range(n,2*n))
    ck(n*d2<=768);C["exact_tent_second_difference_variation_bounds"]+=1
# Diagonal L0 counter to absolute x/y sum, correct rank-marked amplitude sign cannot be thrown out.
m=5;raw=S[m];ss=sum(np.hypot(*v) for v in raw.values());t0=zero
for v in raw.values():t0=add(t0,v)
ck(ss>2*np.hypot(*t0));C["wrong_absolute_record_sum_controls"]+=1
print(json.dumps(dict(**C,status="PASS",scope="Independent finite controls for the unnormalized complete hit fiber; no assumed fixed-map limiting energy."),indent=2,sort_keys=True))
