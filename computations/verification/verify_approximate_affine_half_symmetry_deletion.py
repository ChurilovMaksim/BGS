"""Finite constituent checks of approximate symmetry sparse-failure multiplicity."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import defaultdict,deque
from fractions import Fraction as F
import random, math, cmath
import numpy as np

L=np.array([[3,-4],[-2,3]],dtype=np.int64);Li=np.array([[3,4],[2,3]],dtype=np.int64);I=np.eye(2,dtype=np.int64)
R=np.diag([1,-1]);C=np.array([[1,-2],[-1,1]],dtype=np.int64)
def power(A,k):
    if k<0:
        a,b=A[0];c,d=A[1];det=int(a*d-b*c);assert abs(det)==1
        return power(np.array([[d,-b],[-c,a]],dtype=np.int64)*det,-k)
    Q=I.copy()
    for _ in range(k):Q=Q@A
    return Q

def points(m):
    A=power(L,m)-I;a,b=A[0];c,d=A[1];det=int(a*d-b*c);D=abs(det)
    adj=np.array([[d,-b],[-c,a]],dtype=np.int64)*(1 if det>0 else -1)
    gens=[tuple(adj[:,j]%D)for j in range(2)]
    X={(0,0)};q=deque(X)
    while q:
        x=q.popleft()
        for g in gens:
            y=((x[0]+g[0])%D,(x[1]+g[1])%D)
            if y not in X:X.add(y);q.append(y)
    assert len(X)==D
    return D,np.array(sorted(X),dtype=np.int64)

def cells(a,D,grid):return tuple(int(x) for x in (a*grid//D).reshape(-1))
def maxdist(a,b,D):
    x=(a-b)%D;return np.max(np.minimum(x,D-x),axis=-1)

rng=random.Random(20261227);patterns=roots=inject=goodsets=0
for m in range(2,7):
    D,X=points(m);h=m//2
    forward=np.stack([X@power(L,j).T%D for j in range(h)],axis=1)
    alltimes=np.stack([X@power(L,j).T%D for j in range(m)],axis=1)
    for rev,B in ((True,R),(True,-R),(True,C@R),(False,-I),(False,C)):
        other=np.stack([X@power(L,-j if rev else h+j).T%D for j in range(h)],axis=1)
        lip=max(int(np.max(np.sum(abs(B),axis=1))),int(np.max(np.sum(abs(power(B,-1)),axis=1))))
        # α=1/20, δ≤1/(100*lip), ε≤1/(100*lip) imply both triangle inequalities
        grid=100*lip;epsden=100*lip
        assert F(lip,grid)+F(2,epsden)<F(1,20)
        assert lip*(F(1,grid)+F(2,epsden))<F(1,20)+F(1,1000)
        # extra slack actually 3/100<1/20
        assert lip*(F(1,grid)+F(2,epsden))<F(1,20)
        miss=sorted(set(range(m))-set(range(h))-{(-j)%m if rev else h+j for j in range(h)})
        assert len(miss)<=2
        for trial in range(3 if m<6 else 2):
            x0=X[rng.randrange(len(X))]
            if trial==0:
                v=((x0 if rev else power(L,h)@x0)-B@x0)%D
            elif trial==1:
                v=((x0 if rev else power(L,h)@x0)-B@x0+np.array([1,0]))%D
            else:
                v=X[rng.randrange(len(X))]
            # one exact set of bad dates per point; allow all k to stress multiplicity
            pred=np.stack([(forward[:,j,:]@B.T+power(L,-j if rev else j)@v)%D for j in range(h)],axis=1)
            bad=maxdist(other,pred,D)*epsden>D
            roots+=len(X);patterns+=1;goodsets+=int(np.sum(~bad))
            # two directions: within each fixed half code, use cells at only bad complementary and missing dates
            for code,comp in ((forward,other),(other,forward)):
                store={};sizes=defaultdict(int)
                for i in range(len(X)):
                    dates=tuple(int(j)for j in np.flatnonzero(bad[i]))
                    # exact small cell code for whole chosen half; a real padded cylinder would force same closeness
                    key=(dates,cells(code[i],D,grid))
                    labels=(cells(comp[i,list(dates),:],D,21),cells(alltimes[i,miss,:],D,21))
                    full=(key,labels)
                    assert full not in store, (m,rev,B,v,full)
                    store[full]=i; sizes[key]+=1;inject+=1
                for (dates,_),size in sizes.items():assert size<=(21**2)**(len(dates)+2)

# Exact bounded label multiplicity count and bad-set entropy estimate.
entropy_cases=0
for h in range(2,101):
    for K in (2,9,441):
        for eta in (F(1,20),F(1,10),F(1,5),F(1,3)):
            r=(eta.numerator*h)//eta.denominator
            observed=sum(math.comb(h,k)*K**k for k in range(r+1))
            t=float(eta); H=-t*math.log(t)-(1-t)*math.log(1-t)
            assert math.log(observed)<=math.log(h+1)+h*(H+t*math.log(K))+1e-10
            entropy_cases+=1

# Fourier test transport error with genuinely approximate inputs, arbitrary
# unit-circle phases and bounded Fourier discrepancy coefficients.
phase_cases=0
for _ in range(500):
    q=rng.randrange(1,20);eps=F(1,10_000);freq=rng.choice([(1,0),(2,0),(0,1),(-1,2)])
    s=0.;t=0.
    for j in range(q):
        pred=(F(rng.randrange(10000),10000),F(rng.randrange(10000),10000))
        actual=tuple(y+F(rng.randrange(-1,2),10000)for y in pred)
        D=complex(rng.uniform(-1,1),rng.uniform(-1,1));
        s+=(D.conjugate()*cmath.exp(-2j*math.pi*float(sum(a*b for a,b in zip(freq,actual))))).real
        t+=(D.conjugate()*cmath.exp(-2j*math.pi*float(sum(a*b for a,b in zip(freq,pred))))).real
    assert abs(s-t)<=2*2*math.pi*sum(map(abs,freq))*float(eps)*q+1e-10
    phase_cases+=1
print('Approximate finite toral half families:',patterns,'root constraints:',roots,'good date matches:',goodsets,'cell tuple injections:',inject)
print('Bad-set entropy budgets:',entropy_cases,'Fourier transport errors:',phase_cases)
print('PASS: structural finite constituents only; physical Gibbs tails remain analytic proof.')
