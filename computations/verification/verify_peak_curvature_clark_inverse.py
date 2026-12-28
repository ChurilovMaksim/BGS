#!/usr/bin/env python3
"""Independent exact cot-Gram and numerical end-to-end checks for the two-weight/peak theorem.
The symbolic fixture chooses rational stereographic nodes and recovers weights by residues,
rather than imposing either Gram identity. No random native-map identity is assumed.
"""
import json
import math
import sys
from fractions import Fraction as F
import random

import numpy as np
from scipy.optimize import brentq
from scipy.linalg import eig

if not __debug__:
    raise SystemExit("refusing optimized mode: assertions are verification guards")


def check(ok, msg):
    if not ok:
        raise AssertionError(msg)


# exact Gaussian rational field as pairs
def add(a,b): return (a[0]+b[0], a[1]+b[1])
def sub(a,b): return (a[0]-b[0], a[1]-b[1])
def mul(a,b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def div(a,b):
    d=b[0]**2+b[1]**2
    return ((a[0]*b[0]+a[1]*b[1])/d,(a[1]*b[0]-a[0]*b[1])/d)
one=(F(1),F(0)); I=(F(0),F(1))
def prod(xs):
    a=one
    for v in xs: a=mul(a,v)
    return a
def circ(t): return ((1-t*t)/(1+t*t),2*t/(1+t*t))
def residues(z,w,alpha):
    out=[]
    for i,xi in enumerate(z):
        den=mul(mul(sub(one,alpha),xi),prod(sub(xi,xj) for j,xj in enumerate(z) if j!=i))
        a,b=div(prod(sub(xi,eta) for eta in w),den)
        check(b==0 and a>0, "positive exact residue")
        out.append(a)
    check(sum(out)==1,"mass normalization")
    return out


def exact_cases():
    rnd=random.Random(207204); count=0; gram=0; scores=0
    for n in range(2,13):
        for trial in range(5):
            vals=sorted(rnd.sample(range(-26,27),2*n)); u=[F(x,5) for x in vals[::2]]; v=[F(x,5) for x in vals[1::2]]
            z=list(map(circ,u)); w=list(map(circ,v)); alpha=div(prod(w),prod(z))
            c,ci=mul(I,div(add(alpha,one),sub(alpha,one))); check(ci==0,"real cot")
            p=residues(z,w,alpha); q=residues(w,z,div(one,alpha))
            C=[[(1+a*b)/(b-a) for b in v] for a in u]
            check(all(sum(q[k]*row[k] for k in range(n))==c for row in C),"row equation")
            check(all(sum(p[i]*C[i][k] for i in range(n))==c for k in range(n)),"column equation")
            for D,r,mass in ((C,q,p),(list(map(list,zip(*C))),p,q)):
                for i in range(n):
                    for j in range(n):
                        g=sum(r[k]*(D[i][k]-c)*(D[j][k]-c) for k in range(n))
                        want=(1+c*c)*((F(1)/mass[i] if i==j else 0)-1)
                        check(g==want,"weighted centered Gram"); gram+=1
                for shift in range(3):
                    dp=[F((j+shift)**2+1,19) for j in range(n-1)]; dp.append(-sum(dp))
                    lhs=sum(r[k]*sum(dp[i]*D[i][k] for i in range(n))**2 for k in range(n))
                    check(lhs==(1+c*c)*sum(vv*vv/pp for vv,pp in zip(dp,mass)),"score isometry");scores+=1
            count+=1
    return count, gram, scores


def forward(x,p,phi):
    n=len(p); c=1/np.tan(phi/2); Y=[]
    def f(t): return float(p@(1/np.tan((t-x)/2)))-c
    gaps=np.diff(np.r_[x,2*np.pi+x[0]])
    for i,g in enumerate(gaps):
        eps=max(2e-14,g*1e-12)
        Y.append(brentq(f,x[i]+eps,x[i]+g-eps,xtol=5e-15,rtol=1e-15))
    y=np.array(Y); C=1/np.tan((y[None,:]-x[:,None])/2)
    q=1/(np.sin(phi/2)**2*(p@(1+C*C)))
    return y,q,C


def value(x,y,p,q,c):
    return float(np.sum((p[:,None]*q[None,:])*np.log(abs(2*np.sin((y[None,:]-x[:,None])/2))))-c*(q@y-p@x)/2)


def solve(p,q,phi):
    # Newton maximization on unwrapped interlacing chamber, independent of the forward root routine.
    n=len(p); c=1/np.tan(phi/2); x=2*np.pi*np.arange(n)/n; y=x+phi/n
    pq=np.outer(p,q)
    for it in range(100):
        C=1/np.tan((y[None,:]-x[:,None])/2)
        gradient=np.r_[-p*(C@q-c)/2,q*(p@C-c)/2][1:]
        stepnorm=np.linalg.norm(gradient,np.inf)
        if stepnorm<2e-13: return x,y
        L=pq*(1+C*C)/4
        H=np.block([[np.diag(np.sum(L,axis=1)),-L],[-L.T,np.diag(np.sum(L,axis=0))]])[1:,1:]
        d=np.r_[0,np.linalg.solve(H,gradient)]; base=value(x,y,p,q,c)
        for k in range(60):
            step=2.**(-k); xx=x+step*d[:n]; yy=y+step*d[n:]
            order=np.column_stack([xx,yy]).ravel()
            if np.all(np.diff(np.r_[order,order[0]+2*np.pi])>0):
                e=value(xx,yy,p,q,c)
                if e>=base+1e-4*step*np.dot(gradient,d[1:])-1e-15:
                    x,y=xx,yy
                    break
        else: raise AssertionError("line search")
    raise AssertionError("Newton failed")


def numerics():
    rng=np.random.default_rng(57643); cases=0; checks=0; maxerr=0.; worst=0.
    for n in [2,3,4,5,7,9,12]:
      for phi in [.43,1.8,np.pi,5.63]:
       for design in range(3):
        p=rng.dirichlet(np.ones(n)*2.5) if design else np.ones(n)/n
        q=rng.dirichlet(np.ones(n)*2.5); x,y=solve(p,q,phi)
        yy,qq,C=forward(x,p,phi)
        maxerr=max(maxerr,np.max(abs(q-qq)), np.max(abs(y-yy)))
        check(np.max(abs(q-qq))<2e-8 and np.max(abs(y-yy))<2e-8,"inverse two arbitrary lists")
        # Actual rank-one unitary eigensystem rather than a second cot evaluation.
        v=np.sqrt(p); u=(np.eye(n)+(np.exp(1j*phi)-1)*np.outer(v,v))@np.diag(np.exp(1j*x))
        ew,vec=eig(u); angles=np.angle(ew)%(2*np.pi); order=np.argsort(angles)
        mass=abs(v@vec[:,order])**2
        check(np.max(abs(angles[order]-y))<2e-8 and np.max(abs(mass-q))<2e-8,"unitary eigensystem")
        check(abs(np.sum(y-x)-phi)<5e-8,"determinant phase")
        q2=.7*q+.3*rng.dirichlet(np.ones(n)*2.5); xx,y2=solve(p,q2,phi)
        dx=xx-x; dy=y2-y; b=(p@dx+q2@dy)/2
        err=np.sqrt(p@((dx-b)**2)+q2@((dy-b)**2))
        rhs=2/np.sin(phi/2)*np.sqrt(np.sum((q2-q)**2/q))
        worst=max(worst,err/rhs);check(err<=rhs+1e-10,"global secant certificate")
        randx=np.r_[0,np.sort(rng.uniform(.08,2*np.pi-.08,n-1))]
        randg=np.diff(np.r_[randx,2*np.pi]); randy=randx+randg*rng.uniform(.12,.88,n)
        cc=1/np.tan((randy[None,:]-randx[:,None])/2); c=1/np.tan(phi/2)
        rr=np.sqrt(p@((cc@q-c)**2)+q@((p@cc-c)**2))
        dx=randx-x;dy=randy-y;b=(p@dx+q@dy)/2
        check(p@((dx-b)**2)+q@((dy-b)**2)<=4*rr**2+1e-11,"global arbitrary trial certificate")
        if phi==np.pi and design==0:
            K=np.sum(1/np.sin((y[None,:]-x[:,None])/2)**2,axis=0)/4
            check(np.max(abs(n/(4*K)-q))<2e-8,"intrinsic marked-free peak law")
            P=np.poly(np.exp(1j*x)); zi=np.roots(np.pad(2*np.polyder(P)/n,(0,1))-P)
            aa=np.sort(np.angle(zi)%(2*np.pi))
            check(np.max(abs(aa-y))<2e-7,"characteristic peak polynomial")
        cases+=1; checks+=5
    # Deliberately adversarial even rectangles: derivative magnitudes constant, gap curvatures change.
    for d in [.3,.7,1.3]:
        x=np.array([0,d,np.pi,np.pi+d]); z=np.exp(1j*x)
        a=np.array([1/np.prod(abs(z[i]-np.delete(z,i))) for i in range(4)])
        yy,qq,C=forward(x,np.ones(4)/4,np.pi)
        check(max(a)-min(a)<1e-12 and max(qq)-min(qq)>1e-2,"even derivative ambiguity not peak ambiguity")
    return dict(numerical_pairs=cases,numerical_checks=checks,peak_tests=7,even_rectangle_negatives=3,
                max_reconstruction_error=float(maxerr),largest_secant_to_bound_ratio=float(worst))


if __name__=="__main__":
    num,gram,score=exact_cases()
    summary=dict(exact_interlacing_cases=num,exact_gram_entries=gram,exact_score_identities=score)
    summary.update(numerics())
    print(json.dumps(summary,sort_keys=True))
