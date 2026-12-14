"""Finite integer rank and composite-grid fiber checks for the balanced defect."""
from collections import Counter
from itertools import product
def require(x,msg):
    if not x:raise ArithmeticError(msg)
def shapes(n,k,w=(0,),t=0):
    if len(w)==n:
        if t==k-1 and w.count(w[0])>=2 and w.count(w[-1])>=2:yield w
        return
    for z in range(min(t+2,k)):yield from shapes(n,k,w+(z,),max(t,z))
def det(v,w):return v[0]*w[1]-v[1]*w[0]
powers=[(0,1)]
for _ in range(10):
    x,y=powers[-1]; powers.append((3*x+4*y,2*x+3*y))
nshape=fiber=mirror=0
for s in range(3,10):
    for p in shapes(s+1,s-2):
        pairs=[]; col=[]
        for a in range(max(p)+1):
            t=[i for i,v in enumerate(p) if v==a]
            for i in t[1:]:
                pairs.append(i+t[0])
                col.append(tuple(x-y for x,y in zip(powers[s-i],powers[s-t[0]])))
        require(len(col)==3,'rank')
        ds=[abs(det(col[i],col[j])) for i,j in [(0,1),(0,2),(1,2)]]
        good=any(ds)
        require(good==(len(set(pairs))>1),(p,pairs,ds))
        if not good:mirror+=1
        if s<=6:
            for N in (5,9,15):
                f=Counter(tuple(sum(col[i][j]*a[i] for i in range(3))%N for j in (0,1)) for a in product(range(N),repeat=3))
                if good:require(max(f.values())<=N*min(d for d in ds if d),(N,p,ds))
                else:require(f[(0,0)]>=N*N,(N,p,f))
                fiber+=1
        nshape+=1
print("exact balanced Weyl defect PASS",nshape,"shapes",mirror,"mirror rank-one",fiber,"finite fiber checks")
