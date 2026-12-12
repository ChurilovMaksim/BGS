#!/usr/bin/env python3
"""Independent exact toral deck-action replay for the bare affine model."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from itertools import product
import json
from random import Random

L=((3,-4),(-2,3))

def step(z): return tuple(sum(a*b for a,b in zip(row,z)) for row in L)
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def wedge(a,b): return a[0]*b[1]-a[1]*b[0]
def norm(a): return max(map(abs,a))

def trajectory(shifts):
    p=(0,0); u=(1,0);v=(0,1)
    for h in shifts:
        p=sub(step(p),h)
        u,v=step(u),step(v)
    a,b,c,d=u[0]-1,v[0],u[1],v[1]-1
    det=a*d-b*c
    z=(Q(-d*p[0]+b*p[1],det),Q(c*p[0]-a*p[1],det))
    out=[z]
    for h in shifts: out.append(sub(step(out[-1]),h))
    assert out[-1]==z
    return out[:-1]

def action(path,shifts):
    x=Q(0)
    for z,h in zip(path,shifts):
        q,p=z
        a,b=step(z)
        x+= (2*q*a-3*q*q-3*a*a)/8-h[1]*(a-h[0])
    return x

def main():
    rng=Random(627812)
    tested=arithmetic=0
    max_disp=Q(0)
    for k,l,g,h in product(range(1,9),range(1,9),(20,21,24),(20,21,24)):
        m=k+l+g+h; A=0; B=k; C=k+g; D=k+g+l
        shifts=[(0,0)]*m
        for i in [B+g//2-1,B+g//2,D+h//2-1,D+h//2]:
            shifts[i]=(rng.randrange(-5,6),rng.randrange(-5,6))
        perm=list(range(A,B))+list(range(D,m))+list(range(C,D))+list(range(B,C))
        newshifts=[shifts[i] for i in perm]
        p,q=trajectory(shifts),trajectory(newshifts)
        w=[sub(q[j],p[perm[j]]) for j in range(m)]
        jump=[sub(p[perm[j]],p[(perm[j-1]+1)%m]) for j in range(m)]
        if not any(jump):continue
        assert max(map(norm,w))<Q(1,100)
        assert max(map(norm,jump))<Q(1,100)
        assert sum(bool(norm(v)) for v in jump)==4
        rem=action(q,newshifts)-action(p,shifts)+sum(wedge(wj,dj) for wj,dj in zip(w,jump))/2
        assert rem.denominator==1
        for t in (1,7,23):
            # Independent lifted-origin/deck relabeling by an arbitrary integral vector at every date.
            r=Random(t)
            n=[(r.randrange(-8,9),r.randrange(-8,9)) for _ in range(m)]
            s=[add(z,a) for z,a in zip(p,n)]
            b=[add(shifts[i],sub(step(n[i]),n[(i+1)%m])) for i in range(m)]
            assert (action(s,b)-action(p,shifts)).denominator==1
            arithmetic+=1
        tested+=1; max_disp=max(max_disp,max(map(norm,w)),max(map(norm,jump)))
    print(json.dumps({"bare_ribbon_orbit_pairs":tested,"deck_relabelings":arithmetic,"max_small_lift_lt_1_over_100":max_disp<Q(1,100),"scope":"exact affine bare model, not nonlinear physical proof; lifted phase in R/Z"},sort_keys=True))
if __name__=='__main__':main()
