import mpmath as mp
import json, random
mp.mp.dps=75
C=0
def check(b,m):
 global C
 if not b: raise RuntimeError(m)
 C+=1
def phi(z):
 if z==0:return mp.mpc(0)
 return mp.ci(abs(z))-mp.euler-mp.log(abs(z))+1j*mp.si(z)
def rect(a,b,c,d,k):
 return (phi(k*b*d)-phi(k*b*c)-phi(k*a*d)+phi(k*a*c))/(1j*k)
def coc(R,x,t):
 p=len(R)
 if t<0:return 1/coc(R,(x+t)%p,-t)
 q,r=divmod(t,p)
 return mp.fprod(R)**q*mp.fprod(R[(x+j)%p] for j in range(r))
rng=random.Random(5193)
# Distinct oriented endpoints and nonconstant cocycles, exact period-one/two/three cycles.
for round_ in range(10):
 p=round_%3+1; d=p*(round_%2+1)
 R=[mp.mpf(rng.randrange(510,600))/100 for _ in range(p)]
 am=[mp.mpf(rng.randrange(51,76))/100 for _ in range(p)]
 ap=[mp.mpf(rng.randrange(51,76))/100 for _ in range(p)]
 bm=[mp.mpf(rng.randrange(51,76))/100 for _ in range(p)]
 bp=[mp.mpf(rng.randrange(51,76))/100 for _ in range(p)]
 N=mp.mpf(41)**(round_%5+1); Rtot=coc(R,0,d); c=1-1/Rtot
 orient=(-1)**round_; k=2*mp.pi*orient*c
 phase=mp.exp(2j*mp.pi*mp.mpf(round_)/13)
 pref=phase/mp.sqrt(Rtot)
 D={}
 for t in range(-48,49):
  total=0j
  for x in range(p):
   y=(x+t)%p; v=N/coc(R,x,t)
   prev=(x-1)%p
   st=[(-bm[x],-bm[prev]/R[prev]),(bp[prev]/R[prev],bp[x])]
   ua=-v*am[y]; ub=v*ap[y]
   Dxt=sum(rect(ua,ub,l,r,k) for l,r in st)
   total+=pref*Dxt
   yn=(y+1)%p; vn=v/R[y]
   # Difference of full intervals versus directly computed hard shell.
   shell=sum(rect(a,b,l,r,k) for a,b in [(ua,-vn*am[yn]),(vn*ap[yn],ub)] for l,r in st)
   Dnext=sum(rect(-vn*am[yn],vn*ap[yn],l,r,k) for l,r in st)
   check(abs(shell-Dxt+Dnext)<mp.mpf('1e-64'),'first physical tiling')
  D[t]=total
 W={t:D[t]-D[t+1] for t in range(-48,48)}
 check(abs(sum(W.values()))<mp.mpf('1e-22'),'zeroth moment')
 check(abs(sum(t*w for t,w in W.items())-p*pref/c)<mp.mpf('1e-22'),'first moment'),
 # Exact double discrete divergence for compact finite zero-padded D (no numerical infinite sums).
 for K in [-19,-1,0,9,25]:
  dd={t:complex(D[t]) for t in range(-12,23)}
  ww={t:dd.get(t,0)-dd.get(t+1,0) for t in range(-13,24)}
  lhs=sum(max(r+s-K+1,0)*v*w.conjugate() for r,v in ww.items() for s,w in ww.items())
  rhs=sum(v*dd.get(K-r,0).conjugate() for r,v in dd.items())
  check(abs(lhs-rhs)<1e-10,'double finite difference hinge anti-diagonal')
# Against wrong sign of factor and wrong line.
dd={0:1,2:2,3:-1}; ww={t:dd.get(t,0)-dd.get(t+1,0) for t in range(-1,4)}
for K in range(-2,8):
 lhs=sum(max(r+s-K+1,0)*v*w for r,v in ww.items() for s,w in ww.items())
 rhs=sum(v*dd.get(K-r,0) for r,v in dd.items())
 check(lhs==rhs,'exact threshold indexing')
check(sum(v*dd.get(-r,0) for r,v in dd.items())!=sum(v*dd.get(1-r,0) for r,v in dd.items()),'wrong anti-diagonal rejected')
print(json.dumps({'status':'PASS','checks':C},sort_keys=True))
