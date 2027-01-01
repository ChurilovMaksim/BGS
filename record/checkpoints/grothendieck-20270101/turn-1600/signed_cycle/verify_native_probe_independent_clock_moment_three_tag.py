"""Finite exact discrete moment filter and flat 3-cell sign controls."""
from fractions import Fraction as F
from collections import Counter
from itertools import permutations
import json

def req(x,lab):
    if not x: raise RuntimeError(lab)

def solve(A,b):
    M=[list(map(F,row))+[F(x)] for row,x in zip(A,b)]
    for i in range(len(b)):
        j=next(j for j in range(i,len(b)) if M[j][i]);M[i],M[j]=M[j],M[i]
        z=M[i][i];M[i]=[x/z for x in M[i]]
        for k in range(len(b)):
            if k!=i:
                z=M[k][i];M[k]=[x-z*y for x,y in zip(M[k],M[i])]
    return [row[-1] for row in M]

def kernel(L):
    A=[[sum(F(s,L)**r for s in range(i*L,(i+1)*L))/L for i in (1,2,3)] for r in range(3)]
    rhs=[-sum(F(s,L)**(r+1) for s in range(1,L))/L for r in range(3)]
    c=solve(A,rhs)
    K=[F(0)]*4*L
    for s in range(1,L):K[s]=F(s)
    for i in (1,2,3):
        for s in range(i*L,(i+1)*L):K[s]=L*c[i-1]
    return K,c
cnt=Counter();adv=Counter();proxies=[]
A0=[[F(1),F(1),F(1)],[F(3,2),F(5,2),F(7,2)],[F(7,3),F(19,3),F(37,3)]]
c0=solve(A0,[-F(1,2),-F(1,3),-F(1,4)])
for L in (2,3,7,10,31,101,301):
    K,c=kernel(L)
    for r in (0,1,2):
        req(sum(K[s]*s**r for s in range(len(K)))==0,('exact moments',L,r))
        cnt['moments']+=1
    req(max(map(abs,c))<10,('bounded windows',L,c))
    req(sum(abs(z) for z in K)<20*L*L,'L1 scale')
    req(sum(s*abs(z) for s,z in enumerate(K))<80*L**3,'first abs')
    proxies.append([L,[float(x) for x in c]])
    cnt['window_bound']+=1
# Exact positive/negative 3x3 center cycle phase exponents.
vals=Counter()
for i in permutations(range(3)):
    for j in permutations(range(3)):vals[sum((i[k]-i[(k+1)%3])*j[k] for k in range(3))]+=1
req(vals==Counter({-3:12,0:12,3:12}),'centers')
req(vals[0]-vals[3]-vals[-3]==-12,'negative')
req(sum(vals.values())==36,'positive spacing')
cnt['center_signs']+=2

def w(t):
    return 16*max(F(0),1-4*abs(t-F(3,2)))**2
def w2(t):
    # different Lipschitz piecewise quadratic, center shifted
    return max(F(0), min(t-F(5,4),F(7,4)-t))*max(F(0), min(t-F(21,16),F(27,16)-t))
def breakpoints(fun):
    return [F(5,4),F(3,2),F(7,4)] if fun==w else [F(5,4),F(21,16),F(3,2),F(27,16),F(7,4)]
max_bound=F(0)
for N,L in ((1001,11),(3001,21),(10001,31),(20001,41)):
    K,_=kernel(L);d=max(1,L//10)
    for s in range(L,N//2+1,max(1,N//200)):
        B=F(s*s*(s-3*d+1)*(s-3*d+2),6*N**3)
        des=K[s] if s<4*L else F(0)
        Z=(des-s)/B
        req(F(s)+Z*B==des,('pointwise tuning',N,s))
        req(abs(Z)<=F(100*(N**3),s**3),('chart mass cap',N,s,Z))
        cnt['pointwise_tag_clock']+=1
    for fun in (w,w2):
        # test all near-breakpoint p, plus sparse p elsewhere
        points=set(range((5*N+3)//4,7*N//4+1,max(1,N//20)))
        for t in breakpoints(fun):
            center=int(N*t)
            points|=set(range(max((5*N+3)//4,center-4*L-2),min(7*N//4+1,center+2)))
        agg=F(0)
        for p in points:
            z=sum(K[s]*fun(F(p+s,N)) for s in range(4*L))
            cross=any(F(p,N)<=t<=F(p+4*L,N) for t in breakpoints(fun))
            if not cross:
                req(z==0,('quadratic window',N,L,p));cnt['away_breakpoint']+=1
            else:
                req(abs(z)<=1000*F(L**3,N),('Lipschitz cusp',N,L,p,z))
                agg+=abs(z);cnt['cross_breakpoint']+=1
            if z:adv['nonexact_at_cusp']+=1
        max_bound=max(max_bound,agg/F(L**4,N))
print(json.dumps({'counts':dict(cnt),'adverse':dict(adv),'moment_limits':[float(x) for x in c0],'window_proxies':proxies,'max_scaled_breakpoint_mass':float(max_bound),'pass':True},sort_keys=True))
