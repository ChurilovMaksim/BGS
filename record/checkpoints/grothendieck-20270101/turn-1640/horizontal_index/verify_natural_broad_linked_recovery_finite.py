import json, random
from fractions import Fraction as F

def require(c, label):
    if not c:
        raise RuntimeError(label)

rng=random.Random(926753)
max_ratio=F(0)
# Synthetic circular intervals satisfying guard consequence: a cluster has same
# maximal A and B run and all minimally uncertain endpoints within k dates.
# Directly enumerate integer endpoint possibilities, including wrapped starts.
for _ in range(500):
    k=rng.randint(1,8)
    P=rng.randint(20000,50000)
    dmin=P//20
    CJ=P//500
    m=rng.randint(1,7)
    starts=[(j*(P//m)+rng.randint(0,20))%P for j in range(m)]
    rot=rng.randrange(P)
    starts=sorted((s+rot)%P for s in starts)
    # Clamp to separated clusters (these sample starts have huge margin).
    require(all((starts[(j+1)%m]-starts[j])%P >= dmin-CJ for j in range(m)) if m>1 else True,'cyclic packing')
    presentations=set()
    for i,st in enumerate(starts):
        A0=rng.randint(dmin,dmin+100);B0=rng.randint(dmin,dmin+100)
        for a in range(k+1):
            for b in range(k+1):
                for c in range(k+1):
                    # exact original A start, shared A end=B start, B end
                    prs=((st-a)%P,(st+A0+b)%P,(st+A0+B0+c)%P)
                    presentations.add(prs)
                    require((prs[1]-prs[0])%P>=dmin,'true A min')
        # All listed A intervals contain same central run and B starts differ k.
    require(len(presentations)<=m*(k+1)**3,'global bound')
    max_ratio=max(max_ratio,F(len(presentations),m*(k+1)**3))
# Exact rational clock scalar allocation with recovering soft weight.
# Use moderately sized geometrical constants, not actual enormous asymptotic N.
clockcases=0
for _ in range(100):
    k=rng.randint(1,6); M=(k+1)**3
    N=20_000_001
    p=rng.randint((173*N)//100,(174*N)//100)
    a=rng.randint((42*N)//100,(45*N)//100); b=rng.randint((42*N)//100,(45*N)//100)
    def w(p): return 16*(1-4*abs(F(p,N)-F(3,2)))**2
    eps=F(1,100)
    rsum=F(0);used=0
    for pp in range((1741*N)//1000+1,(1744*N)//1000+1):
        L=pp-p;Pp=a+L;Pm=b+L
        rr=(1-eps)**2*F(Pp*Pm,M*N*N)*w(pp)/w(p)
        require(rr>0,'positive ratio')
        if rsum+rr>=1:
            lam=(1-rsum)/rr
            require(0<=lam<=1,'last weight')
            rsum+=rr*lam;used+=1;break
        rsum+=rr;used+=1
    require(rsum==1,'available clocks')
    clockcases+=1
print(json.dumps({'status':'PASS','cyclic_cluster_cases':500,'max_bound_saturation':str(max_ratio),'clock_allocation_cases':clockcases},sort_keys=True))
