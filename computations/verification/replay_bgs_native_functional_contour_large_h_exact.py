"""Finite exact functional-word preimages, seams and pivot incidences."""
from itertools import product
from math import gcd

def require(v,label):
    if not v:raise RuntimeError(label)
total=0; tested=0
for k in range(6,13):
    for lag in range(1,k):
        h=gcd(k,lag)
        if h<3:continue
        for w in product((0,1),repeat=k):
            total+=1
            f=[(j+lag*w[j])%k for j in range(k)]
            n=[f.count(j) for j in range(k)]
            R=n.count(0)
            require(n.count(2)==R and max(n)<=2,'skip/repeat balance')
            cut=sum(w[j]!=w[(j+lag)%k] for j in range(k))
            require(cut==2*R,'tested cut total')
            require(all(n[(j+lag)%k] and n[(j-lag)%k] for j in range(k) if n[j]==0),'skip neighbor veto')
            switches=[j for j in range(k) if w[j]!=w[(j+1)%k]]
            c=len(switches)
            paired={f[j] for j in range(k) if (f[j]+1)%k==f[(j+1)%k]}
            require(len(paired)>=k-c-R,'paired seam lower')
            for j in switches:
                z=f[j];v=(z+1)%k
                require(f[(j+1)%k]!=v,'distinct switch targets')
                require(f[(j-1)%k]!=v,'no accidental reverse strand')
                tested+=1
            if c==0 or all(n):require(all(w[j]==w[(j-lag)%k] for j in range(k)),'both functional condition')
print(f'{total} exact functional chart counts and {tested} switch pivots')
