"""Finite exact labelled-cycle identity; not a band asymptotic."""
from math import comb

def parts(n,k,w=(0,),M=0):
    if len(w)==n:
        if M+1==k: yield w
        return
    for z in range(min(M+2,k)):
        if max(M,z)+1+n-len(w)-1>=k:
            yield from parts(n,k,w+(z,),max(M,z))
def ensure(ok, data):
    if not ok: raise ArithmeticError(data)
def run():
    partitions=active_terms=clumped=band_cases=0
    for m in range(7,11):
        data=list(parts(m,m-3))
        for r in range(3,(m-1)//2+1):
            band_cases+=1
            by_shape={}
            for p in data:
                windows=[{(i+j)%m for j in range(r+1)} for i in range(m)]
                freq=[p.count(x) for x in p]
                support=[i for i in range(m) if freq[i]>1]
                ensure(len(support)<=6,("support",p))
                elig=[i for i,W in enumerate(windows)
                      if len(W)-len({p[j] for j in W})>=3]
                support_elig=[i for i,W in enumerate(windows) if set(support)<=W]
                ensure(elig==support_elig,("windows",p,r,elig,support_elig))
                lifts=[(max((j-i)%m for j in support),i) for i in support]
                s,origin=min(lifts)
                coeff=0
                for mask in range(1,1<<len(elig)):
                    subset=[i for j,i in enumerate(elig) if mask>>j&1]
                    gaps=[(subset[(j+1)%len(subset)]-i)%m or m for j,i in enumerate(subset)]
                    ensure(sum(g>r for g in gaps)==1,("clumps",p,subset,gaps))
                    d=m-max(gaps)+r
                    ensure(d<=2*r,("span",p,subset,d))
                    coeff+=1 if len(subset)%2 else -1
                    clumped+=1
                ensure(coeff==int(s<=r),("coefficient",m,r,p,s,coeff))
                if coeff:
                    ensure(sum(t==s for t,_ in lifts)==1,("minimal arc",p,s))
                    q=tuple(p[(origin+j)%m] for j in range(s+1))
                    convert={}; key=tuple(convert.setdefault(x,len(convert)) for x in q)
                    by_shape[key]=by_shape.get(key,0)+1
                    active_terms+=1
                partitions+=1
            ensure(all(v==m for v in by_shape.values()),("rotations",m,r,by_shape))
            ensure(len(by_shape)==comb(r,3)+10*comb(r,4)+15*comb(r,5),("count",m,r,len(by_shape)))
    print("rank-three single-insertion replay PASS",band_cases,partitions,active_terms,clumped)
if __name__=="__main__": run()
