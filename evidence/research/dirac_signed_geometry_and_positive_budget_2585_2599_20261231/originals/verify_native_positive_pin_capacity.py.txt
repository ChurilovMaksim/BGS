"""Finite controls for capacity, the label-Palm Jensen bound, and sharp constants."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as F
import cmath
import itertools
import json
import math
import random

def d(x,y,N):return abs((x-y+N/2)%N-N/2)
def z(x):return cmath.exp(2j*math.pi*x)
def q(t,N,a,b):
    return math.log1p(math.sinh(b/N)*math.sinh(a/N)/(math.sinh((b-a)/(2*N))**2+math.sin(math.pi*t/N)**2))
def g(s):return -math.expm1(-s)

def exact_jensen(n,ys,L,stats):
    dist=lambda t:min(t%n,(-t)%n)
    f=lambda t:F(1+dist(t)**2,2+dist(t)**2)
    B=[sum(dist(y-v)<=2*L for v in ys) for y in ys]
    avg=F(sum(B),n);base=math.floor(avg)
    full=F(0);first=F(0);jens=F(0)
    for x in range(n):
        S=[i for i,y in enumerate(ys) if dist(x-y)<=L]
        m=len(S)
        full+=1-math.prod((f(x-y) for y in ys),start=F(1))
        if m:
            pi=math.prod(f(x-ys[i]) for i in S)
            exact=sum((1-f(x-ys[i])**m)/m for i in S)
            assert 1-pi>=exact  # untouched local Jensen, exact rational
            for i in S:assert m<=B[i] and (1-f(x-ys[i])**m)/m>=(1-f(x-ys[i])**B[i])/B[i]
        stats['exact_local_Jensen_sites']+=1
    for t in range(-L,L+1):
        H=lambda v:(1-f(t)**v)/v
        for v in range(1,n+1):assert H(v)+H(v+2)>=2*H(v+1)
        coeffs=sum(H(v) for v in B)
        interpolation=(1-(avg-base))*H(base)+(avg-base)*H(base+1)
        assert coeffs>=n*interpolation
        jens+=n*interpolation;first+=coeffs
        stats['exact_discrete_convex_Palm_tests']+=1
    assert full>=first>=jens
    stats['exact_full_pair_population_bounds']+=1

def min_cover(ys,N):
    x=sorted(ys);n=len(x);best=n
    for cuts in range(1,1<<n):
        idx=[i for i in range(n) if (cuts>>i)&1]
        cost=0.0
        for ix,t in enumerate(idx):
            stop=idx[(ix+1)%len(idx)]
            if stop<=t:stop+=n
            # Consecutive labels t,...,stop-1 constitute the group.
            span=x[(stop-1)%n]+(N if stop-1>=n else 0)-x[t]
            cost+=span+math.sqrt(stop-t)
        best=min(best,cost)
    return best

def physical(n,ys,stats):
    a,b=.7,1.6
    cap=min_cover(ys,n)
    P=0;T=0
    A,C=math.exp(-(b+a)/n),math.exp(-(b-a)/n)
    for i in range(769):
        x=n*(i+.321)/769
        Q=sum(q(x-y,n,a,b) for y in ys)
        P+=g(Q)
        V=sum(1/(1+d(y,x,n)**2) for y in ys)
        T+=(V>.5)
        raw=-2*a+sum(2*(math.log(abs(1-C*z((x-y)/n)))-math.log(abs(1-A*z((x-y)/n)))) for y in ys)
        assert abs(raw+Q)<2e-12
        stats['physical_grid_pin_identities']+=1
    value=n*P/769;vol=n*T/769
    assert .05*cap<=value<=3*cap
    assert cap<=2.1*vol and vol<=5*cap
    stats['exact_cover_quadrature_controls']+=1

def mu(S,y,a,b):
    n=2*int((60+math.log(S))/2*120)+2
    lo=-.5*math.log(S)-35
    hi=math.log(.5)
    step=(hi-lo)/n
    tor=0.0
    for j in range(n+1):
        v=math.exp(lo+j*step)
        Y=math.log1p(math.sinh(a/S)*math.sinh(b/S)/(math.sinh((b-a)/(2*S))**2+math.sin(math.pi*v)**2))
        fw=2*g(S*Y)**y*v
        tor+=(1 if j in (0,n) else (4 if j%2 else 2))*fw
    # The omitted exponential-coordinate tail is below 2*exp(lo);
    # the test only checks scale ratios, not a certified quadrature enclosure.
    return step*tor/3

def critical(stats):
    a,b=.7,1.6
    C1=2*math.sqrt(a*b/math.pi);C2=C1*(2-math.sqrt(2))
    gam=.25
    C0=(a*b)**gam*math.gamma(.5-gam)/(math.sqrt(math.pi)*math.gamma(1-gam))
    Cmid=math.sqrt(a*b)/math.pi
    data={}
    for S in (1e8,1e20,1e50):
        vals=[S**gam*mu(S,gam,a,b)/C0,
              math.sqrt(S)*mu(S,.5,a,b)/(math.log(S)*Cmid),
              math.sqrt(S)*mu(S,1,a,b)/C1,math.sqrt(S)*mu(S,2,a,b)/C2]
        data[str(S)]=[round(v,8) for v in vals]
    last=data['1e+50']
    assert max(abs(1-last[i]) for i in (0,2,3))<1e-6
    assert abs(last[1]-1)<.035
    assert abs(last[1]-1)<abs(data['100000000.0'][1]-1)
    # Concavity is deliberately not asserted above gamma=1.
    assert g(.001)**2<g(.002)**2/2
    stats['scaled_escape_ratios_q_quarter_half_one_two']=data

def main():
    stats={'exact_local_Jensen_sites':0,'exact_discrete_convex_Palm_tests':0,'exact_full_pair_population_bounds':0,
           'physical_grid_pin_identities':0,'exact_cover_quadrature_controls':0}
    rng=random.Random(310531)
    for n in range(6,23):
        configs=[list(range(n)),[0]*n,[i%3 for i in range(n)]]
        configs += [[rng.randrange(n) for _ in range(n)] for _ in range(8)]
        for Y in configs:
            for L in range(1,(n-1)//4+1):
                exact_jensen(n,Y,L,stats)
            if n<=10:physical(n,Y,stats)
    critical(stats)
    print(json.dumps(stats,sort_keys=True))
if __name__=='__main__':main()
