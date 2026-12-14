"""Exact geometric guards and optional numerical stress diagnostic."""
from collections import Counter
import math
import sys
from fractions import Fraction

def require(test, label):
    if not test:
        raise ArithmeticError(label)

def roots(x,m,n):
    if len(x)==1:
        return np.zeros(0),np.zeros(0)
    v=-np.sqrt(m/n)
    v[-1]+=1
    H=np.eye(len(x))-2*np.outer(v,v)/np.dot(v,v)
    u=np.exp((2j*np.pi/n)*x)
    a=np.linalg.eigvals(((H * u) @ H)[:-1,:-1])
    return np.angle(a)*n/(2*np.pi)%n, n*(1-abs(a))

def stress(x,m,n):
    y,l=roots(x,m,n)
    idx=np.searchsorted(x,y,side="right")-1
    idx%=len(x)
    groups=Counter(idx[l<.5])
    g=np.roll(x,-1)-x
    g[-1]+=n
    require(all(v==1 for v in groups.values()), "two thin roots in one gap")
    short=np.flatnonzero(g<=.25)
    require(all(groups[j]==1 for j in short), "short gap without thin root")
    ratio=max([l[k]/g[j]**2 for k,j in enumerate(idx) if l[k]<.5 and g[j]<=.25], default=0)
    require(ratio<7, "short-gap depth bound")
    stationary=[]
    for phase in np.linspace(0,1,7,endpoint=False):
        X=np.bincount(np.floor((x-phase)%n).astype(int),weights=m,minlength=n)
        b=np.floor((x-phase)%n).astype(int)
        for h in (1/512,1/32,.5,64):
            S=np.bincount(np.floor((y[l<h]-phase)%n).astype(int),minlength=n)
            S+=np.bincount(b,weights=m-1,minlength=n).astype(int)
            lo=4 if h==64 else math.ceil(max(4,math.sqrt(7/h)))
            hi=54 if h==64 else 1
            require(max(X-S)<=lo and max(S-X)<=hi, "bin discrepancy")
            stationary.append((h,int(max(X-S)),int(max(S-X))))
    return len(short),ratio,stationary

def exact_controls():
    q=Fraction
    checked=0
    for i in range(1,513):
        d=q(i,512)
        for n in (128,129,257,1000):
            if d<=q(1,2):
                require((2-d/n)/(1+d)>1, "pole exclusion ratio")
                require((1+(1-d/n))**2>4*d, "Poisson core exceeds half")
                require(7*(2-d-d/n)>10, "quadratic depth coefficient")
                checked+=3
            if d>=q(1,2):
                require(d*(2-d-d/n)>q(10,16), "intermediate depth exclusion")
                checked+=1
    for i in range(1,513):
        d=q(i,2048)
        l=q(1,2)+q(127,2)*q(i-1,511)
        require(2*d*(1+10*d*d)<1, "no-center phase bound")
        require(q(3,2)/(l+40/l)>q(1,54), "deep root on a single bin")
        require(l*l+40<81*l, "independent denominator rearrangement")
        checked+=3
    require(3+2*(3+q(12,3))==17, "discrete pair envelope")
    print("short-gap exact geometric controls:", checked+1)

def numerical_controls():
    global np
    import numpy as np
    rng=np.random.default_rng(20261214)
    summaries=[]
    for n in (128,257):
        for k in range(10):
            x=np.sort(rng.uniform(0,n,n))
            if k%2==0:
                x[:20]=np.linspace(.1,2.1,20)+(.001*rng.uniform(size=20))
                x=np.sort(x)
            require(len(set(x))==n,"unexpected tie")
            summaries.append(stress(x,np.ones(n),n))
        x=np.arange(0,n,8.)+.7
        m=np.full(len(x),8.)
        m[-1]=n-sum(m[:-1])
        summaries.append(stress(x,m,n))
        summaries.append(stress(np.array([.7]),np.array([n]),n))
    print("diagnostic cases",len(summaries),"short gaps",sum(s[0] for s in summaries),"max depth/gap²",max(s[1] for s in summaries))
    for h in (1/512,1/32,.5,64):
        s=[(a,b) for _,_,q in summaries for z,a,b in q if z==h]
        print("h",h,"max X-C,C-X",max(a for a,b in s),max(b for a,b in s))
if __name__=="__main__":
    exact_controls()
    if sys.argv[1:]==["--numerical"]:
        numerical_controls()
    elif sys.argv[1:]:
        raise SystemExit("use --numerical for the optional stress control")
