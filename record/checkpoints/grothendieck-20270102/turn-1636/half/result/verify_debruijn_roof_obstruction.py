from itertools import product
from fractions import Fraction as Q
import collections,json,math
def debruijn(K,k):
    a=[0]*(K*k);seq=[]
    def db(t,p):
        if t>k:
            if k%p==0:seq.extend(a[1:p+1])
        else:
            a[t]=a[t-p];db(t+1,p)
            for j in range(a[t-p]+1,K):
                a[t]=j;db(t+1,t)
    db(1,1);return seq
cnt=dict(words=0,motif_times=0,clock=0,canonical=0)
for K in (3,5,7):
 for k in (1,2,3,4):
    seq=debruijn(K,k);d=len(seq)
    if d!=K**k:raise ValueError('word length')
    for s in range(1,k+1):
        H=collections.Counter(tuple(seq[(i+j)%d] for j in range(s)) for i in range(d))
        if len(H)!=K**s or set(H.values())!={K**(k-s)}:raise ValueError('word')
        cnt['words']+=len(H)
    gaps=[max(1,round(10*(-math.log(1-(l+.5)/K)))) for l in seq]
    if sum(gaps)%2==0:gaps[0]+=1
    T=sum(gaps);p=3;N=p*T;r=p*d;a=Q(r,N)
    sites=set()
    x=0
    for g in gaps*p:sites.add(x);x+=g
    if x!=N or len(sites)!=r or N%2!=1:raise ValueError('sites')
    # count in each T-long interval by rolling update
    C=sum(i in sites for i in range(T))
    for j in range(N):
        if C!=d:raise ValueError('QE')
        C-=int(j in sites);C+=int((j+T)%N in sites)
        cnt['motif_times']+=1
    for q in (d,2*d,3*d,r):
        for j in range(d):
            val=sum((gaps[(j+i)%d] for i in range(q)))
            if Q(val)*a/q!=1:raise ValueError('clock')
            cnt['clock']+=1
    for m in range((5*N+3)//4,7*N//4+1):
        if m%N==0:raise ValueError('rigid form factor')
        cnt['canonical']+=1
print(json.dumps(cnt,sort_keys=True))
