#!/usr/bin/env python3
"""Exact finite controls: defect observation map, mixed boundary, and edge-clock
rounding. All numeric brackets are certified rational; no native tower computed."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
import json


def norm2(v):return sum(x*x for x in v)
def sub(u,v):return [a-b for a,b in zip(u,v)]
def scl(a,v):return [a*x for x in v]
def D(v,w):return [v[-1]*w[-1]]+[v[j]*w[j] for j in range(len(v)-1)]
def observe(v,w,f,t):
    out=[]
    for _ in range(t):
        out.append([a*b for a,b in zip(f,v)]);v=D(v,w)
    return out,v
def atan_bracket(x,n):
    # Alternating sums through n and n+1 terms.
    p=sum(((-1)**j)*x**(2*j+1)/(2*j+1) for j in range(n))
    nxt=p+(-1)**n*x**(2*n+1)/(2*n+1)
    return min(p,nxt),max(p,nxt)
def sin_bracket(x,n):
    q=x;s=F(0)
    for k in range(n):
        s+=q;q*=-x*x/((2*k+2)*(2*k+3))
    return min(s,s+q),max(s,s+q)
def ceil(x):return -((-x.numerator)//x.denominator)
def sturm(n,x,extra_terminal=False):
    # Leading principal minors of the tridiagonal matrix minus x²I.
    # An additional +1 at the last site is the two-Dirichlet negative control.
    prev,p=0,1;sgn=1;negative=0;y=x*x
    for j in range(n):
        d=(2 if j+1<n or extra_terminal else 1)-y
        prev,p=p,d*p-prev
        nz=(p>0)-(p<0)
        if nz:negative+=(nz!=sgn);sgn=nz
    return negative+(p==0)
def main():
    obs=unit=brackets=clocks=0
    roots=[F(0),F(3,5),F(4,5),F(1)]
    comp=[F(1),F(4,5),F(3,5),F(0)]
    for n in range(2,13):
        for off in range(4):
            w=[roots[(i+off)%4] for i in range(n)]
            f=[comp[(i+off)%4] for i in range(n)]
            for v in [[F((i%3)-1,3) for i in range(n)],[F((2*i+1)%5,7) for i in range(n)]]:
                for t in range(1,10):
                    O,vt=observe(v,w,f,t)
                    assert sum(norm2(y) for y in O)==norm2(v)-norm2(vt);obs+=1
                    for z in [1,-1]:
                        left,_=observe(sub(D(v,w),scl(z,v)),w,f,t)
                        shift=O[1:]+[[x*q for x,q in zip(f,vt)]]
                        assert left==[sub(shift[j],scl(z,O[j])) for j in range(t)]
                        unit+=1
    # Certify a short rational pi enclosure with Machin's identity using
    # alternating rational arctangents, then exact sin brackets and Sturm.
    a,b=atan_bracket(F(1,5),20);c,d=atan_bracket(F(1,239),6)
    pi0=F(314159265358979323846,10**20);pi1=pi0+F(1,10**20)
    assert pi0<16*a-4*d<16*b-4*c<pi1
    for t in range(1,65):
        lo=2*sin_bracket(pi0/(4*t+2),7)[0]
        hi=2*sin_bracket(pi1/(4*t+2),7)[1]
        Q=10**7
        low=F((lo*Q).__floor__()-1,Q)
        high=F(ceil(hi*Q)+1,Q)
        assert sturm(t,low)==0 and sturm(t,high)==1
        brackets+=1
    # Check upper/lower clock rounding with a literal positive margin.
    for m in range(12,101):
        x=F(1,m);tip=pi0*m/2
        up=2*((tip-2).__floor__()//2)
        low=ceil(tip+2)
        assert pi1*m/2-5<up<=pi0*m/2-2
        assert pi1*m/2+2<=low<=pi0*m/2+4
        assert sturm(up,x+F(1,10*up**2))==0
        assert sturm(low,x-F(1,10*low**2))>=1
        clocks+=1
    # Replacing Neumann termination by a second Dirichlet cut changes
    # the edge constant: the same fixed threshold yields a different count.
    assert sturm(4,F(1,2))==1 and sturm(4,F(1,2),True)==0
    print(json.dumps({"status":"pass","arithmetic":"exact integer/Fraction","defect_energy_identities":obs,"defect_shifted_observations":unit,"certified_rational_sturm_edge_brackets":brackets,"two_clock_rounding_guards":clocks,"dirichlet_vs_neumann_negative_control":True,"native_tower_simulated":False},sort_keys=True))
if __name__=="__main__":main()
