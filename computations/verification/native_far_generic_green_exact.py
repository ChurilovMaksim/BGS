"""Finite exact modular Green/rank checks for forward block permutations."""
from random import Random
from itertools import product
rng=Random(20261223)
p=41
N=p**2
def need(test,tag):
    if not test:raise ArithmeticError(tag)
root=next(x for x in range(17,N,p) if x*x%N==2)
lam=(3+2*root)%N
def perm(order):
    a=[0]*len(order)
    for i,j in zip(order,order[1:]+order[:1]):a[i]=j
    return a
def pref(order,L):
    q=[0]*len(L);v=0
    for i in order:q[i]=v;v+=L[i]
    return q
def matP(order,t):
    k=len(order);P=[[0]*k for _ in range(k)]
    for j in range(k):
        P[order[(j+1)%k]][order[j]]=t if j==k-1 else 1
    return P
def rank(A):
    a=[[x%p for x in r] for r in A];n=len(a);r=0
    for j in range(n):
        piv=next((i for i in range(r,n) if a[i][j]),None)
        if piv is None:continue
        a[r],a[piv]=a[piv],a[r];s=pow(a[r][j],-1,p);a[r]=[x*s%p for x in a[r]]
        for i in range(n):
            if i!=r:
                s=a[i][j];a[i]=[(x-s*y)%p for x,y in zip(a[i],a[r])]
        r+=1
    return r
def cycles(a):
    s=set();c=0
    for i in range(len(a)):
        if i not in s:
            c+=1;j=i
            while j not in s:s.add(j);j=a[j]
    return c
def supported(weights):
    k=len(weights);v=[rng.randrange(N) for _ in weights];u=0;z=next((i for i in range(1,k) if (weights[i]-weights[u])%p),None)
    if z is None:v[u]=(v[u]-sum(v))%N
    else:
        A=sum(v[i] for i in range(k) if i not in (u,z))%p
        B=sum(weights[i]*v[i] for i in range(k) if i not in (u,z))%p
        rz=((weights[u]*A-B)*pow((weights[z]-weights[u])%p,-1,p))%p
        ru=(-A-rz)%p
        v[u]=p*rng.randrange(N//p)+ru;v[z]=p*rng.randrange(N//p)+rz
    need(sum(v)%p==0 and sum(x*y for x,y in zip(weights,v))%p==0,'net support')
    return v
def divt(x,t):
    x%=N
    need(x%p==0 and (t-1)%p==0,'division only on support')
    return (x//p)*pow((t-1)//p,-1,N//p)%(N//p)
def phase(a,b,order,t):
    two=pow(2,-1,N);A=sum(a)%N;B=sum(b)%N
    area=sum(a[i]*b[j]-b[i]*a[j] for q,i in enumerate(order) for j in order[q+1:])
    return (two*area+B*(divt(A,t)+two*A))%N
def green(b,order,t):
    return [(divt(sum(b),t)+sum(b[j] for j in order[order.index(i)+1:]))%N for i in range(len(b))]
for it in range(60):
    k=rng.randrange(4,11);L=[rng.randrange(1,10) for _ in range(k)];L[-1]+=(-sum(L))%5
    if sum(L)%p==0:L[-1]+=5
    m=sum(L);t=pow(lam,m,N);aord=list(range(k));bord=[0]+rng.sample(list(range(1,k)),k-1)
    A=perm(aord);B=perm(bord);invA=[A.index(i) for i in range(k)]
    pa=pref(aord,L);pb=pref(bord,L);dv=[pow(lam,(q-r)%(p*(p-1)),N) for q,r in zip(pb,pa)]
    need(all(x==pow(lam,q-r,N) for x,q,r in zip(dv,pb,pa)),'modular exponent')
    P=matP(aord,t);P0=matP(bord,t)
    PP=[[P0[i][j]*dv[i]*pow(dv[j],-1,N)%N for j in range(k)] for i in range(k)]
    diff=[[ (PP[i][j]-P[i][j])%N for j in range(k)] for i in range(k)]
    expected=k-cycles([invA[B[i]] for i in range(k)])
    need(rank(diff)==expected,'permutation rank')
    for i,j in product(range(k),repeat=2):
        val=pow(lam,pa[i]-pa[j],N)*diff[i][j]%N
        want=((int(i==B[j])-int(i==A[j]))*pow(lam,L[j],N))%N
        need(val==want,'weighted-conjugation identity')
    for _ in range(5):
        a=supported(dv);b=supported([pow(x,-1,N) for x in dv])
        al=[x*y%N for x,y in zip(a,dv)];bl=[x*pow(y,-1,N)%N for x,y in zip(b,dv)]
        f=green(b,aord,t);fl=green(bl,bord,t);fp=[x*y%N for x,y in zip(fl,dv)]
        need((phase(a,b,aord,t)-phase(al,bl,bord,t))%N==sum(x*(y-z) for x,y,z in zip(a,f,fp))%N,'full trace phase')
print('PASS: 60 profiles, 300 supported phase and weighted-rank checks')
