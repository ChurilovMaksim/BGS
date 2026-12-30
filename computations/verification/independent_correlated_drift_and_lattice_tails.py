"""Portable controls for the tagged invariant-drift theorem; no project imports."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if not __debug__ or sys.flags.optimize:
    raise SystemExit('optimized Python is unsupported for checked mathematical controls')
from math import sin,cos,tan,pi,log,ceil,floor,fsum
from cmath import exp
from fractions import Fraction as Q
import hashlib,json
from collections import Counter
c=Counter(); e={}
def check(k,x):
    if not x: raise AssertionError(k)
    c[k]+=1
def err(k,x):
    e[k]=max(abs(x),e.get(k,0.0))
# Meromorphic Herglotz disk at i*pi*f. Both the boundary drift and intensity
# are made out of the SAME angle: rare large drift observes a different
# intensity than Haar. No Cauchy noise independent of R is introduced.
for j in range(1,14):
    f=(18+j)/27; delta=(10+j%5)/40; m=f-delta
    co={1:complex(j%4-2,2+j%3)/170,2:complex(j%3-1,j%2+1)/390}
    check('positivity_and_strict_drift_branch',m>sum(map(abs,co.values())) and delta>2*sum(k*abs(v) for k,v in co.items()))
    def modes(t):return {k:v*exp(2j*pi*k*t) for k,v in co.items()}
    def wr(t):
        aux=sum(modes(t).values())
        return -pi*delta/tan(pi*t)+pi*aux.real,m+aux.imag
    def pr(t):
        return m*t-sum(z.real/(2*pi*k) for k,z in modes(t).items())
    def pw(t):
        return -delta*log(sin(pi*t))+sum(z.imag/(2*k) for k,z in modes(t).items())
    def root(y):
        lo,hi=0.,1.
        for _ in range(64):
            mid=(lo+hi)/2
            if wr(mid)[0]<y:lo=mid
            else:hi=mid
        return (lo+hi)/2
    r0=m+sum(co.values()).imag
    for x in (100,450,2000,11000,49000):
        lo,hi=root(-x),root(x)
        cp=pw(hi)-pw(lo);err('x_times_abs_truncated_drift',x*cp)
        check('zero_conditional_principal_moment',abs(cp)<1.9/x)
        for u,w in [(lo,pr(lo)-pr(0)),(1-hi,pr(1)-pr(hi))]:
            err('x_times_one_sided_tail_bias',x*(x*u-delta))
            check('separate_sign_drift_tails',abs(x*u-delta)<1.6/x)
            check('extreme_tagged_intensity',abs(x*w-delta*r0)<1.6/x)
            if x>40000:
                check('independent_intensity_countercontrol', abs(w/u-r0)<0.0001 and abs(w/u-m)>.01)
    # interior finite Fourier sum is the disk constant, at all t and radii;
    # scalar W,R second moments are not used in that identity.
    for radius in (.3,.6,.82):
        for t in (.04,.19,.55,.91):
            def v(z):
                a=sum(v*z**k for k,v in co.items())
                return 1j*pi*(m+delta*(1+z)/(1-z))+pi*a
            val=sum(exp(1j*t*v(radius*exp(2j*pi*k/256))) for k in range(256))/256
            check('coupled_analytic_disk_mean',abs(val-exp(-pi*f*t))<5e-14)
# A non-Cauchy purely discrete asymmetric heavy-tail test of the off-zero
# Fourier lemma. At +l*n for n odd, -l*n for n even with mass a/n^2.
# Re phi = M - a*pi*l*abs(t)/2 + a*(l*t)^2/4 on the first period;
# Im phi'(t)=a*l*log(2*cos(l*t/2)) by the alternating cosine series.
for ell in (Q(1,2),Q(1),Q(7,3)):
    l=float(ell)
    for a0 in (Q(1,5),Q(2,7)):
        a=float(a0)
        for n in (71,184,591,2304):
            x=l*n
            # Alternating signed truncated first moment, including exact threshold.
            mean=a*l*fsum((1 if j%2 else -1)/j for j in range(1,n+1))
            check('alternating_lattice_principal_moment',abs(mean-a*l*log(2))<=a*l/n)
            # Controlled positive and negative tails incl full infinite remainder.
            for parity in (0,1):
                stop=20*n
                s=fsum(1/(j*j) for j in range(n+1,stop+1) if j%2==parity)
                first=stop+1 if (stop+1)%2==parity else stop+2
                # monotone step-2 integral below/above the remainder
                low=a*x*(s+1/(2*first));high=a*x*(s+1/(2*first)+1/(first*first))
                check('separate_lattice_tail_interval',abs((high+low)/2-a*l/2)<2*a*l/n and high>=low)
            # compactly-supported test u²(u-A)²(B-u)². Evaluate each
            # orientation separately, compare to integral (B-A)^5/30.
            for A,B in ((.25,1.25),(1.5,2.25),(.4,2.4)):
                lim=a*l/2*(B-A)**5/30
                for parity in (0,1):
                    val=a*l/n*fsum((m/n-A)**2*(B-m/n)**2 for m in range(ceil(A*n),floor(B*n)+1) if m%2==parity)
                    err('off_zero_lattice_weak_error',val-lim)
                    check('off_zero_compensated_fourier_limit',abs(val-lim)<a*l*(B-A+1)**4/n**2)
# Saturated disk exact Laurent coefficients of real and imaginary parts:
# use rational Gaussian pairs, no Fourier sampling. Control orthogonality
# and variance with polynomial degrees 1..7 and complex coefficients.
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def mul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def dc(p,q):
    s=(Q(0),Q(0))
    for k in p:s=add(s,mul(p[k],q.get(-k,(Q(0),Q(0)))))
    return s
for deg in range(1,8):
    for j in range(1,20):
        w={};rr={}
        for k in range(1,deg+1):
            x=Q((j*k+2)%7-3,20*deg);y=Q((3*j+k)%9-4,17*deg)
            w[k]=(x/2,y/2);w[-k]=(x/2,-y/2);rr[k]=(y/2,-x/2);rr[-k]=(y/2,x/2)
        check('exact_saturated_second_moments',dc(w,w)==dc(rr,rr) and dc(w,rr)==(0,0))
out={'method':'correlated meromorphic disks; alternating asymmetric lattice tails; rational saturated Laurent products','counts':dict(sorted(c.items())),'maxima':{k:float('%.11g'%v) for k,v in sorted(e.items())}}
print(json.dumps(out,indent=2))
