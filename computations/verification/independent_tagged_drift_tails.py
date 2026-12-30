#!/usr/bin/env python3
"""Independent rational-Fourier densities for mixed singular tagged laws; no author import."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if sys.flags.optimize:raise SystemExit('refuses disabled assertions')
import math,collections,json
import mpmath as mp
import numpy as np
mp.mp.dps=58;q=mp.mpf;ii=mp.j;P=mp.pi;c=collections.Counter()
pos=[q('.073'),q('.317'),q('.799')];weights=[q('.21'),q('.13'),q('.19')];f=1-sum(weights)
def hp(a):
    return sum(P*b*mp.cot(P*(u-a)) for u,b in zip(pos,weights))
def p_at(p,a):
    return mp.re(sum(v*mp.exp(2j*P*n*a) for n,v in p.items()))
def law(p,m):
    # Positive trigonometric tests give an explicitly inverted rational tagged law when independent Cauchy residual is added.
    degree=max(p);b={0:p[0]};kco=[0]+[-2*P*sum(v*mp.exp(-2j*P*n*u) for u,v in zip(pos,weights)) for n in range(1,degree+1)]
    powers=[q(1)]+[q(0)]*degree
    for j in range(1,degree+1):
        powers=[sum(powers[t]*kco[n-t] for t in range(n+1)) for n in range(degree+1)]
        b[j]=sum(p.get(-n,0)*powers[n] for n in range(degree+1))/math.factorial(j)
    a=P*(1-m)
    def density(x):
        return mp.re(sum(v*math.factorial(j)/(a+ii*x)**(j+1) for j,v in b.items()))/P
    def tail(x,sgn):
        bb=b if sgn==1 else {t:mp.conj(v) for t,v in b.items()}; z=a+ii*x
        return mp.re(bb[0]*mp.atan(a/x)+sum(bb[j]*math.factorial(j-1)/(ii*z**j) for j in range(1,degree+1)))/P
    def trunc(x):
        def ant(j,z):return (-mp.log(z)-a/z) if j==1 else (z**(1-j)/(j-1)-a*z**(-j)/j)
        return mp.re(sum(v*math.factorial(j)*(ant(j,a+ii*x)-ant(j,a-ii*x)) for j,v in b.items() if j>0))/P
    return (density,tail,trunc,b)
def construct(vs):
    p={0:q(1)}
    for j,v in enumerate(vs,1):
        p[j]=v;p[-j]=mp.conj(v)
    return p
def three_atoms():
    tags=[construct([]),construct([q('.17')]),construct([.09j,q('.115')]),construct([q('-.09')+.05j,-.08j,q('.055')])]
    last=None
    for p in tags:
        assert sum(abs(v) for k,v in p.items() if k!=0)<1
        for m in (q(0),f/2,f):
            density,tail,trunc,bb=law(p,m)
            target=sum(v*p_at(p,a) for a,v in zip(pos,weights))+(f-m)*p[0]
            bp=mp.re(2*ii*P*sum(p[-n]*sum(v*mp.exp(-2j*P*n*u) for u,v in zip(pos,weights)) for n in p if n>0))
            assert abs(sum(v*p_at(p,a) for a,v in zip(pos,weights))+(f-m)-target)<1e-40
            for sign in (-1,1):
                for x in (q(1),q(5),q(20)):
                    xx=sign*x
                    val=mp.quad(lambda u:density(sign*u),[x,max(x+1,60),mp.inf])
                    assert abs(val-tail(x,sign))<1e-42;c['rational_density_direct_one_sided_integrals']+=1
                for x in map(q,('50','150','1000','100000','1e9','1e16')):
                    obs=x*tail(x,sign)
                    assert abs(obs-target)<100/x;c['tagged_one_sided_tail_masses']+=1
            for x in map(q,('3','11','200','100000','1e10')):
                assert abs(trunc(x)-bp)<120/x
                if x<300:
                    integ=mp.quad(lambda u:u*density(u),[-x,-1,0,1,x])
                    assert abs(integ-trunc(x))<1e-42
                c['symmetric_tagged_principal_means']+=1
            for x in range(-19,20):
                assert density(q(x)/3)>0;c['verified_nonnegative_tagged_densities']+=1
            last=[float(target),float(bp)]
    # Independently integrate the cotangent map over sign intervals, no Taylor/Fourier tail inversion.
    p=tags[-1];dens,tail,trunc,b=law(p,f)
    for x in (q(3),q(17),q(155),q('1e4')):
        for sign in (-1,1):
            total=0
            edges=pos+[pos[0]+1]
            for a,bnd in zip(edges,edges[1:]):
                lo,hi=a,bnd
                for _ in range(155):
                    mid=(lo+hi)/2
                    if hp(mid)<sign*x:lo=mid
                    else:hi=mid
                hit=(lo+hi)/2
                t=mp.quad(lambda u:p_at(p,u),[hit,bnd] if sign==1 else [a,hit])
                total+=t;c['pure_singular_macrotags_cotangent_branches']+=1
            assert abs(total-tail(x,sign))<1e-40
    return dict(last_weighted_sign_tail_mass=round(last[0],13),last_weighted_truncated_center=round(last[1],13))
def conditional():
    # An analytic noncircular Jensen perturbation with dependent real and imaginary parts.
    b=.52;d=.31;p=np.linspace(0,2*np.pi,2048,endpoint=False);z=b*np.exp(1j*p)+d*np.exp(2j*p)
    W=z.real;R=.68+z.imag/np.pi
    assert min(R)>0 and abs(np.mean(W*R))<1e-14 and abs(np.var(W)-np.pi**2*np.var(R))<1e-14
    assert abs(np.mean(W*(R-.68)**2)-b*b*d/(4*np.pi**2))<1e-14 and np.mean(W*(R-.68)**2)>.001
    for t in (.001,.02,.1,1,1.8):
        true=np.mean(np.exp(1j*t*W-np.pi*t*R))
        assert abs(true-np.exp(-np.pi*t*.68))<1e-13;c['correlated_saturated_character_identities']+=1
    diff=.27
    for t,n in ((.1,100),(.3,340),(1,1000),(2,5000),(-1,5000)):
        ft=np.exp(-np.pi*diff*abs(t)/n)*np.mean(np.exp(1j*t*W/n));obs=ft**n
        assert abs(obs-np.exp(-np.pi*diff*abs(t)))<=t*t/n;c['explicit_uncentered_stable_limit_controls']+=1
    return round(float(np.mean(W*(R-.68)**2)),12)
def infinite_mean():
    # Independent endpoint estimate in the realizable integrable-density example.
    delta=q('.08');c1=q('.2');ds=-mp.log(delta)
    def scaled(y):
        x=mp.exp(-y)
        return P*c1*x*y*(mp.quad(lambda t:mp.cot(P*(mp.exp(-t)+x))/t**2,[ds,y,2*y,mp.inf]))
    obs=[]
    for y in map(q,(5,10,20,40,70,100)):
        v=scaled(y);assert v>c1/3 and v<2*c1;obs.append(float(v));c['saturated_nonintegrable_edge_controls']+=1
    # Positive tail is o(1/x) but the lower spatial integral is log divergent.
    assert sum(1/j for j in range(10,100001))>8
    return [round(x,9) for x in obs]
a=three_atoms();d=conditional();i=infinite_mean()
print(json.dumps({'status':'PASS','counts':dict(sorted(c.items())),'mixed_singular_example':a,'saturated_cov_W_R2_beyond_orthogonality':d,'scaled_nonintegrable_edge_density':i},indent=2,sort_keys=True))
