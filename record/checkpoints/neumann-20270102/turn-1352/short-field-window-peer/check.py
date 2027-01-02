from fractions import Fraction as Q
import math, json, random
import numpy as np
count=0
def check(b, msg):
    global count
    if not b: raise RuntimeError(msg)
    count+=1
# Exact contour majorants, conservative rational constants.
D=10**80; delta=Q(1,10**68); piup=Q(22,7)
a=Q(4,5)
check(8*(36/(2*a)+24/(2*a*a)+4/a**3)<500,'HS polynomial integral')
rho=Q(172,1000)
check((3*rho*delta+delta*(1+3*delta))/(1-delta*(1+3*delta))<3*delta,'invariant ball')
check((rho+delta*(1+3*delta))/(1-2*delta)<Q(18,100),'quotient contraction')
check((1+3*delta)**2/(1-2*delta)<3,'kernel sensitivity')
check(Q(245,100)*(Q(18,100)*2*10**9+3*10**8)<2*10**9,'Holder graph recurrence')
check(2*(10**8*delta*(1+3*delta)+2*10**9*delta**2)<Q(1,10**59),'argument Holder')
check(2*Q(283,100)*Q(1,10**59)/(1-Q(448,1000))+206*3*delta<Q(2,10**58),'two tails')
check(128*(Q(1,10**61)+24*piup*Q(1,10**61)+Q(2,10**58))<Q(1,10**54),'full contour bound')
for n in range(10,50):
    N=41**n
    check(Q(N,10**10)>10**6,'R0 squared')
    t=round(n*math.log(41)/math.log(3+2*math.sqrt(2)))
    check(2*t<=206,'fixed finite calendar')
N=41**49
cap=Q(192*3**26,N)+Q(10**29*207*(D+N),D*D)
check(cap<Q(229,10**51),'calibrated cap')
G=cap+Q(1,10**54)
check(G<Q(230,10**51),'complete G')
check(N*G*G<Q(57,10**20),'scaled square')
# Window frame on genuine periodic residue calendars, arbitrary starts and wrap.
rng=random.Random(230198)
def step(x,M):
    u,v=x; return ((5*u+2*v)%M,(2*u+v)%M)
for M in [41,41**2,41**3]:
    for k in range(1,16):
        w=(rng.randrange(-k,k+1)%M,rng.randrange(-k,k+1)%M)
        cycle=[w]; y=step(w,M)
        while y!=w:
            cycle.append(y); y=step(y,M)
        p=len(cycle)
        targets=set(cycle[:min(5,p)])
        for _ in range(30):
            T=rng.randrange(1,3*p+2); start=rng.randrange(-3*p,3*p)
            for x in targets:
                c=sum(cycle[j%p]==x for j in range(start,start+T))
                check(c<=T//p+1,'arbitrary start/wrap single orbit bound')
# Gram inequality and rank bound for random normalized finite vectors.
nr=np.random.default_rng(43310)
for dim in [2,3,7,17]:
    for L in range(1,15):
        for _ in range(18):
            X=nr.normal(size=(dim,L))+1j*nr.normal(size=(dim,L))
            X=X/np.maximum(np.linalg.norm(X,axis=0),1)
            Gm=X.conj().T@X
            S=X@X.conj().T/L
            cap=1+2*sum(abs(Gm[i,j]) for i in range(L) for j in range(i+1,L))
            check(np.linalg.eigvalsh(Gm)[-1]<=cap+1e-10,'Gram bound')
            vals=np.linalg.eigvalsh(S)
            for s in range(1,dim+1):
                check(sum(vals[-s:])<=s*vals[-1]+1e-10,'rank inequality')
# Adverse controls: omit the +1 in non-dividing windows, bounded-window frame.
check(1>Q(1,41),'missing +1 at a single occupied time')
check(np.linalg.eigvalsh(np.diag([1/7,0]))[-1]>=1/7,'bounded window obstruction')
print(json.dumps({'status':'PASS','checks':count,'level49_G_cap':float(Q(230,10**51)),'level49_scaled_square_cap':float(N*G*G)},sort_keys=True))
