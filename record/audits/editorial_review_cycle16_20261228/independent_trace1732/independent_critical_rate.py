#!/usr/bin/env python3
"""TRACE1732 conductor-one exact weighted native rate and maximizer recertified by independent outward Chebyshev arithmetic."""
from fractions import Fraction as Q
from math import factorial
from collections import defaultdict,Counter
from itertools import product
import argparse,json
p=41;SCALE=10**65
def need(x,msg):
    if not x:raise ArithmeticError(msg)
def ceil(x):return -((-x.numerator)//x.denominator)
class I:
    def __init__(self,a=0,b=None):
        if b is None:b=a
        self.l=Q(a*SCALE).__floor__();self.u=ceil(Q(b*SCALE));need(self.l<=self.u,'ordered interval')
    @classmethod
    def raw(cls,l,u):
        x=cls();x.l=l;x.u=u;need(l<=u,'ordered raw interval');return x
    def __add__(a,b):
        if not isinstance(b,I):b=I(b)
        return I.raw(a.l+b.l,a.u+b.u)
    __radd__=__add__
    def __neg__(a):return I.raw(-a.u,-a.l)
    def __sub__(a,b):return a+(-b if isinstance(b,I) else -I(b))
    def __mul__(a,b):
        if not isinstance(b,I):
            r=Q(b);z=[a.l*r,a.u*r]
            return I.raw(min(z).__floor__(),ceil(max(z)))
        z=[x*y for x in (a.l,a.u) for y in (b.l,b.u)]
        return I.raw(min(z)//SCALE,-((-max(z))//SCALE))
    __rmul__=__mul__
    def text(a):return [str(Q(a.l,SCALE)),str(Q(a.u,SCALE))]
def atan(d,n):
    total=sum((Q((-1)**j,(2*j+1)*d**(2*j+1)) for j in range(n)),Q(0));next=total+Q((-1)**n,(2*n+1)*d**(2*n+1))
    return min(total,next),max(total,next)
x,y=atan(5,52),atan(239,26);pi=I(16*x[0]-4*y[1],16*x[1]-4*y[0])
# Only one small-angle cosine evaluated by Lagrange Taylor; all other cosines
# derived by independent Chebyshev recurrence cos((j+1)t)=2cos(t)cos(jt)-cos((j-1)t).
x=pi*Q(2,p);term=I(1);C=I(1);xx=x*x
for j in range(1,32):
    term=term*xx;C=C+term*Q((-1)**j,factorial(2*j))
tail=Q(1,6)**64/factorial(64);need(x.u<Q(1,6)*SCALE,'small-angle tail bound')
C=C+I(-tail,tail)
cos=[I(1),C]
for j in range(2,21):cos.append(C*cos[-1]*2-cos[-2])
# Reconstruct ordinary-centered symbol independently from modular coefficient formula
# and parity rephasing (-1)^(b*l).
r={-8:-1,-7:-2,-6:-1,-1:2,0:4,1:2,6:-1,7:-2,8:-1}
g={}
for l in (-1,0,1):
    for b in range(-9,10):
        R=r.get(b,0)
        re=(2000*(abs(b)==7)+100*R-400*(b==0) if l==0 else -3*R)
        im=(5*(r.get(b+1,0)-r.get(b-1,0)) if l==0 else -4*l*R)
        re*=(-1)**abs(b*l);im*=(-1)**abs(b*l)
        if re or im:g[b,l]=(re,im)
need(len(g)==32,'32 exact native coefficients')
def T(v):b,l=v;return (3*b+2*l,4*b+3*l)
def mod(v):return tuple(i%p for i in v)
hh={}
# Independently use backward T^{-1} to identify lag perturbations at target.
lag=[]
for v,(a,b) in g.items():
    u=(3*v[0]-2*v[1],-4*v[0]+3*v[1])
    h=a*a+b*b
    if u in g:
        x,y=g[u];h+=2*(a*x+b*y);lag.append([u,v,a*x+b*y])
    hh[v]=h
need(sorted(lag)==[[(-1,1),(-1,-1),-28],[(1,-1),(1,1),-28]],'exact lag-one native correction')
need(all(h>0 and hh[-v[0],-v[1]]==h for v,h in hh.items()) and sum(hh.values())==6603188,'positive h table and covariance')
need(Q(sum(hh.values()),4000**2)==Q(1650797,4000000),'native covariance')
# Directly sum five dates per seed, without precombined rotated-weight input.
tracks=[]
for v,h in hh.items():
    a=mod(v);seen=set()
    for j in range(5):
        need(a not in seen,'primitive 5-cycle');seen.add(a);tracks.append((a,h));a=mod(T(a))
    need(a==mod(v),'complete five date orbit')
S=sum(h for _,h in tracks);need(S==33015940,'total weight')
def histogram(a):
    x,y=a;cnt=Counter()
    for (v,w),h in tracks:
        d=(v*y-w*x)%p;cnt[min(d,p-d)]+=h
    return cnt
def score(hist):
    ans=I()
    for d,h in hist.items():ans=ans+cos[d]*Q(h,S)
    return ans
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--bad-orbit',action='store_true');ap.add_argument('--bad-gap',action='store_true');args=ap.parse_args()
    buckets={a:histogram(a) for a in product(range(p),repeat=2) if a!=(0,0)}
    scores={a:score(h) for a,h in buckets.items()}
    # Find candidate from actual intervals, then prove strict separation of all others.
    first=max(scores,key=lambda a:scores[a].l);H=buckets[first];ties={a for a,h in buckets.items() if H==h}
    need(len(ties)==10 and (19,0) in ties,'exact ten-way optimizing histogram')
    expected=set();v=(19,0)
    for _ in range(5):expected.update({mod(v),mod((-v[0],-v[1]))});v=T(v)
    need(ties==expected,'exact maximizing orbit')
    if args.bad_orbit:need((1,0) in ties,'false maximizing orbit')
    rho=scores[first];runner=max(scores[a].u for a in scores if a not in ties)
    need(runner<rho.l and Q(runner,SCALE)<Q('.786'),'strict interval gap to every nonmaximizing residue')
    literal={0:6601788,1:13000800,4:200,5:203600,6:13121800,7:40400,9:100,10:976,11:41000,12:400,13:100,15:400,16:1800,17:400,18:100,19:1976,20:100}
    need(dict(H)==literal,'literal exact C0')
    rate=(I(1)-rho)*Q(1650797,4000000)
    lower,upper=Q('.06817116525962'),Q('.06817116529861')
    if args.bad_gap:lower=Q('.069')
    need(Q(rate.l,SCALE)>lower and Q(rate.u,SCALE)<upper,'registered rate enclosure')
    print(json.dumps(dict(scope='finite conductor-one native exact weighted rate/optimizers only; analytical higher conductors and channel asymptotics retained, not fixed pin',scores=len(scores),h_sum=sum(hh.values()),lag=lag,top_histogram=dict(H),maximizers=sorted(ties),rho=rho.text(),runner_upper=str(Q(runner,SCALE)),lambda_star=rate.text(),all_residues_sha256=__import__('hashlib').sha256(repr([(a,sorted(h.items())) for a,h in sorted(buckets.items())]).encode()).hexdigest()),sort_keys=True))
if __name__=='__main__':main()
