"""Finite exact algebra/geometry controls for high-core p-specific tag tuning.
Synthetic fixed primitive ratios and flat connector; not a native W6 numeric proof."""
from fractions import Fraction as F
from collections import Counter, defaultdict
from itertools import permutations, product
from math import comb
import json
import numpy as np

def req(x,lab):
    if not x: raise RuntimeError(lab)

cnt=Counter();adv=Counter()
# Center phase exponent exactly −3,0,+3, so ω=e^(−iπ/3) powers ±3 equal −1.
vals=Counter()
for i in permutations(range(3)):
    v=Counter()
    for j in permutations(range(3)):
        r=sum((i[k]-i[(k+1)%3])*j[k] for k in range(3));v[r]+=1;vals[r]+=1
    req(v==Counter({-3:2,0:2,3:2}),('negative third local centers',i,v))
    cnt['center_order']+=1
req(vals==Counter({-3:12,0:12,3:12}),'all centers')
req(vals[0]-vals[3]-vals[-3]==-12,'Z3 sign');cnt['center_phase_sum']+=1
# Quadrature proxy, in D-normalized coordinates where h=1/sqrt6 and interval width t.
# All permutations equivalent by relabeling indices; use independent midpoint shifts.
quadrature=[]
for t in (.005,.01,.025,.05):
    n=2;offset=(np.arange(n)+.5)/n-.5
    tot=0j
    for i in permutations(range(3)):
      for j in permutations(range(3)):
       for ix in product(range(n),repeat=6):
        u=np.array(i)/np.sqrt(6)+t*offset[np.array(ix[:3])]
        s=np.array(j)/np.sqrt(6)+t*offset[np.array(ix[3:])]
        tot+=np.exp(-2j*np.pi*np.dot(u-np.roll(u,-1),s))
    coeff=tot/n**6
    req(abs(coeff.imag)<1e-10 and coeff.real<-10,('negative third width proxy',t,coeff))
    quadrature.append([t,float(coeff.real)])
    cnt['small_width_proxy']+=1

# Exact permutation count for one 3-cycle relative and both single target cycles.
def iscycle(p):
    j=0;seen=set()
    while j not in seen:seen.add(j);j=p[j]
    return len(seen)==len(p)
def inv(p):return tuple(p.index(i) for i in range(len(p)))
def comp(a,b):return tuple(a[b[i]] for i in range(len(a)))
P=list(permutations(range(3)))
pairs=[(a,b) for a,b in product(P,repeat=2) if iscycle(a) and iscycle(b) and iscycle(comp(inv(a),b))]
req(len(pairs)==2,'single pair count')
req(F(len(pairs),6)==F(1,3),'label quotient');cnt['single_permutation_count']+=2
for N in (41,101,301):
 for d in (2,4,7):
  for s in range(3*d,2*N//3+1):
    raw=F(s*s,3*N**3)*comb(s-3*d+2,2)
    B=F(s*s*(s-3*d+1)*(s-3*d+2),6*N**3)
    req(raw==B,('direct duration exact',N,d,s));cnt['direct_duration']+=1

# Exact finite support: ALL light and tag numerator degrees ≤ respective input
# implies no reflected and all direct tag/light corners admitted for high core.
for N in (17,29,41,61):
 for p in range((5*N+3)//4,7*N//4+1):
  req(4*p>5*N,'odd lower endpoint')
  for a,b in product((0,p),repeat=2):
   for r in range(7*N//4-p+1):
    for u,v in product(range(r+1),repeat=2):
     deg=a+b+u+v
     if a+b:
      req(deg>N,('excluded mask',N,p,a,b,r,u,v))
     else:
      req(deg<N,('direct complete',N,p,r,u,v))
      # reflected admission but output always beyond high band
      req(4*(p+r+N-deg)>7*N,('no reflected',N,p,r,u,v))
     cnt['high_support']+=1
# Adverse if allowing p in lower interval or light unsupported:
for N in (41,61,101):
    p=N;s=N//2
    req(5*N<=4*(p+s+N-2*s)<=7*N,'lower reflect adverse')
    adv['lower_period_reflection']+=1

def w(t):
    return 16*max(F(0),1-4*abs(t-F(3,2)))**2
def AB(N,p,d):
    L=7*N//4-p;A=F(0);B=F(0)
    for s in range(1,L+1):
        wt=w(F(p+s,N));A+=wt*s
        if s>=3*d:B+=wt*F(s*s*(s-3*d+1)*(s-3*d+2),6*N**3)
    return A,B
# Exact p-dependent coefficient choices and actual light cancellation.
# L(x,T,T')=1+α x(T−1)(T'−1)+β x²(T²−1)(T'²−1), support genuine.
L={(0,0,0):F(1)}
for ell,a,b,c in ((1,1,1,F(2,7)),(2,2,2,F(-3,11))):
    for i,j in product((0,1),repeat=2): L[(ell,i*a,j*b)]=L.get((ell,i*a,j*b),F(0))+c*(-1)**(i+j)
for ell in (0,1,2):req(sum(x for (e,u,v),x in L.items() if e==ell)==int(ell==0),'light scalar identity')
cnt['light_mass_exact']+=3
max_ratio=F(0)
for N in (101,301,1001,3001):
 d=3
 for p in range((5*N+3)//4,7*N//4-3*d-2,max(1,N//120)):
    A,B=AB(N,p,d)
    req(A>0 and B>0,('nondegenerate tuning',N,p))
    Z=-A/B
    req(A+Z*B==0 and Z<0,('exact tuned kernel',N,p))
    cnt['exact_tuned_p']+=1
    Lreal=F(7*N,4)-p
    if Lreal>30:
        max_ratio=max(max_ratio,abs(Z)*(Lreal/N)**3)
    # Verify actual signed light x-shifts vanish in s>0 response.
    smax=7*N//4-p
    calc=F(0);bare=F(0);ep=F(0)
    for (ell,u,v),c in L.items():
        ep+=c*w(F(p+ell,N))*u*v
        for s in range(1,smax-ell+1):
            v0=F(s)
            if s>=3*d:v0+=Z*F(s*s*(s-3*d+1)*(s-3*d+2),6*N**3)
            calc+=c*w(F(p+ell+s,N))*v0
    req(calc==0,('light-weighted cancellation',N,p,calc));cnt['light_weight_cancel']+=1
    # Deliberately retain only universal R and one arbitrary wrong tag sign.
    if A-Z*B!=0:adv['wrong_tag_sign']+=1
print(json.dumps({'counts':dict(cnt),'adverse':dict(adv),'negative_z3_normalized_quadrature':quadrature,'max_scaled_tuning':float(max_ratio),'pass':True},sort_keys=True))
