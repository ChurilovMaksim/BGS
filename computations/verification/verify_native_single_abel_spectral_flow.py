#!/usr/bin/env python3
"""Finite controls for passive Abel identifiability. No numerical claim that a real oracle returns infinite precision."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if sys.flags.optimize:raise SystemExit('refusing disabled assertions')
import math,itertools,collections,json
from fractions import Fraction as Q
import mpmath as mp
import numpy as np
from scipy.optimize import brentq
from sympy import QQ, QQ_I as Z
C=collections.Counter();ii=Z(0,1)
def bez(a,b):
    if b==0:return 1,0
    x,y=bez(b,a%b);return y,x-(a//b)*y
def ratios(x):return [a/b for a in x for b in x]
def alg():
    nodes=[Z(QQ(a,c),QQ(b,c)) for a,b,c in [(1,0,1),(3,4,5),(5,12,13),(8,15,17),(20,21,29)]]
    for n in (2,3,4,5):
        x=nodes[:n]; g=collections.Counter(ratios(x))
        assert len(g)==n*(n-1)+1
        for D,b in ((1,1),(2,3),(3,5),(4,7),(7,5)):
            curve={a**D:u*a**b for a,u in g.items()}
            assert len(curve)==len(g)
            e,f=bez(D,b); assert e*D+f*b==1
            recovered={u**e*v**f for u,v in curve.items() if u!=Z.one}
            assert recovered==set(g)-{Z(1,0)};C['gaussian_exact_pole_bezout']+=len(recovered)
            for h in range(2*len(g)):
                ref=sum(v*u**h for u,v in curve.items())
                date=b+h*D
                assert ref==sum(a**date for a in x)*sum(a**(-date) for a in x)
                C['gaussian_exact_progression_coefficients']+=1
            for z in (Z(QQ(1,7),0),Z(QQ(2,7),QQ(1,5)),Z(QQ(-1,4),QQ(1,6))):
                assert sum(v/(1-z*u) for u,v in curve.items())==sum((a/c)**b/(1-z*(a/c)**D) for a in x for c in x)
                C['rational_kernel_values']+=1
    # Polynomial tag record keeps real attenuation degree separate from all imaginary exponents.
    # No transcendence test is purported: these exact identities mirror the algebraic grouping.
    for d in range(1,11):
        for h in range(1,15):
            L=collections.Counter();R=collections.Counter()
            for a,b in itertools.product(range(d),range(h)):
                L[(a,2*b-h,3*b+2)]+=a+1;R[(a,2*b-h,3*b+2)]+=a+1
            # A coefficient cannot be hidden by moving one term to another radial degree.
            key=next(iter(R));R[key]-=1;R[(d+1,*key[1:])]+=1
            assert L!=R and sum(L.values())==sum(R.values());C['formal_radial_degree_guard']+=1
def orbit(x,p):
    return min(tuple(sorted((s*(a-b))%p for a in x)) for b in x for s in (-1,1))
def finite_competitors():
    p=67; truth=(0,1,5,21)
    # B3 verified directly in this finite cyclic control.
    assert len({sum(y)%p for y in itertools.combinations_with_replacement(truth,3)})==math.comb(len(truth)+2,3)
    D,b=6,5; target={(D*((i-j)%p)%p,b*((i-j)%p)%p) for i in truth for j in truth if i!=j}
    for yz in itertools.combinations(range(1,p),len(truth)-1):
        y=(0,)+yz
        found={(D*((i-j)%p)%p,b*((i-j)%p)%p) for i in y for j in y if i!=j}
        assert (found==target)==(orbit(y,p)==orbit(truth,p))
        C['finite_competitor_configurations']+=1
    # A finite homogeneous ambiguity if B3 is dropped.
    A=(0,1,4,6);B=(0,1,3,7)
    assert collections.Counter((a-b)%12 for a in A for b in A)==collections.Counter((a-b)%12 for a in B for b in B)
    assert orbit(A,12)!=orbit(B,12);C['homometric_countercontrol']+=1
    for D,b,p in ((6,4,72),(10,6,90),(9,3,81),(8,4,80)):
        g=math.gcd(D,b);A=(0,1,5);B=(p//g,1,5)
        assert orbit(A,p)!=orbit(B,p)
        for j in range(31):
            assert sorted((a*(b+j*D))%p for a in A)==sorted((x*(b+j*D))%p for x in B)
            C['noncoprime_global_countercontrols']+=1
    for D,b in ((2,7),(3,8),(5,12),(7,11)):
        for j in range(18):
            assert abs(sum(np.exp(2j*np.pi*np.arange(D)*(b+j*D)/D)))<1e-11
            C['dimension_alias_countercontrols']+=1
def unstable():
    z=np.exp(-.8); D,b=5,2
    def val(x):
        g=np.exp(1j*(x[:,None]-x[None,:]));return (g**b/(1-z*g**D)).sum().real
    x=np.array([0.,.73,2.1]);v=val(x);els=[]
    for h in (.014,.01,-.015,.022):
        f=lambda t:val(np.array([0.,x[1]+h,t]))-v
        rr=brentq(f,x[2]-.04,x[2]+.04)
        def sep(y):return min(max(abs(np.exp(1j*(xs-xs[0]))-np.exp(1j*(y-y[0])))) for perm in itertools.permutations(x) for xs in (np.array(perm),-np.array(perm)))
        for k in (3,5,7,9,11):
            y=np.round(np.array([0,x[1]+h,rr]),k)
            assert sep(y)>.004 and abs(val(y)-v)<30*10**(-k)
            C['fixed_distance_near_datum']+=1
        els.append(float(rr))
    return els
def physical():
    n=41;mp.mp.dps=103;roots=[mp.exp(mp.j*2*mp.pi*k/n) for k in range(n)]
    M=mp.matrix(n);A=mp.matrix(n)
    def r(k):return (1-roots[7*k%n].real)*(1+roots[k%n].real)
    for i in range(n):
        A[i,i]=roots[i*7%n].real+r(i)/10+r(i)*roots[i].imag/100-mp.mpf('.1')
        j=(i+1)%n; A[i,j]=mp.mpc(-3,-4)*r((i+pow(2,-1,n))%n)/1000;A[j,i]=A[i,j].conjugate()
        for j in range(n):M[i,j]=roots[-pow(8,-1,n)*(3*i*i-2*i*j+3*j*j)%n]/mp.sqrt(n)
    assert mp.mnorm(A,'inf')<2
    P=mp.eye(n);c=[]
    for h in range(5):
        raw=sum(P[j,j] for j in range(n));ap=sum(A[j,k]*P[k,j] for j in range(n) for k in (j,(j+1)%n,(j-1)%n))
        c.append(2*mp.re(mp.j*raw.conjugate()*ap));P=P*M
    assert mp.mnorm(P-mp.eye(n)*P[0,0],'inf')<mp.mpf('1e-96')
    tau=n*mp.mpf('1e-80');rows=[]
    for D,b,ss in ((41,42,mp.mpf('.5')),(61,62,mp.mpf(1)),(62,61,mp.mpf('0.75'))):
        R=mp.exp(-ss);g=R**5
        d=sum(R**j*c[(b+D*j)%5]*((b+D*j)/(1-g)+5*D*g/(1-g)**2) for j in range(5))*tau
        # A uniform second derivative bound: |d_t^2 I_h|<=4*N^2*h^2*||A||^2 for real t,
        # since differentiating a product of h unitaries contributes h^2 bounded terms.
        ssq=b*b/(1-R)+2*b*D*R/(1-R)**2+D*D*R*(1+R)/(1-R)**3
        error=8*tau**2*n*n*ssq
        assert error<mp.mpf('1e-145') and abs(d)>mp.mpf('1e-95')
        rows.append(dict(D=D,b=b,s=mp.nstr(ss,3),native_minus_bare_abel=mp.nstr(d,18),absolute_error_lt='1e-145'))
    return rows
alg();finite_competitors()
print(json.dumps(dict(finite_tests=C,continuous_control_roots=unstable(),literal_41=physical(),scope='Finite controls; no uniform reconstruction from finite precision.'),sort_keys=True,indent=2))
