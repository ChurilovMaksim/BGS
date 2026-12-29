"""Independent finite/lattice counterchecks for native_true_w6_planck_angle_sharp_moderate_tails.
Does not build W6 roots or establish the pressure asymptotic.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from collections import Counter
from math import comb, log, exp, sqrt, pi, ceil, floor
import cmath
import json
from scipy.stats import binom
import mpmath as mp


def controls():
    n=Counter(); worst=0.; mp.mp.dps=165
    for m in range(4,32):
        for p0 in (Q(1,3),Q(1,2),Q(3,5)):
            for k0 in range(1,m):
                p1=Q(k0,m)
                if p1==p0:continue
                sign=1 if p1>p0 else -1; H=[k for k in range(m+1) if sign*(k-k0)>=0]; odds=p1*(1-p0)/(p0*(1-p1));
                tilt=(p0/p1)**k0*((1-p0)/(1-p1))**(m-k0)
                calc=sum(Q(comb(m,k))*p0**k*(1-p0)**(m-k) for k in H)
                repl=tilt*sum(Q(comb(m,k))*p1**k*(1-p1)**(m-k)*odds**(k0-k) for k in H)
                assert calc==repl
                # The closed half-space contains threshold atom; omitting it is not exact.
                assert calc>calc-Q(comb(m,k0))*p0**k0*(1-p0)**(m-k0)
                n['exact_binomial_tilt_with_atom']+=1
    for sign in (-1,1):
        for p0 in (.27,.5,.61):
            for m in (50_000,100_000,300_000,1_000_000):
                desired=sign*m**-.25; p1=p0*exp(desired)/(1-p0+p0*exp(desired)); k0=round(m*p1);p1=k0/m
                t=log(p1*(1-p0)/(p0*(1-p1))); v=p1*(1-p1); I=p1*log(p1/p0)+(1-p1)*log((1-p1)/(1-p0));
                lp=binom.logsf(k0-1,m,p0) if sign>0 else binom.logcdf(k0,m,p0)
                target=-m*I-log(abs(t)*sqrt(2*pi*m*v));tr=abs(exp(lp-target)-1)/(abs(t)+1/(m*t*t)); assert tr<2.; worst=max(worst,tr);n['floating_rare_lattice_moderate_tails']+=1
    # For fixed positive, non-vanishing t the lattice saddle prefactor is different.
    m=10000;p0=.5;p1=.6; k0=int(m*p1);t=log(1.5);v=p1*(1-p1);I=p1*log(p1/p0)+(1-p1)*log((1-p1)/(1-p0));
    rel=exp(binom.logsf(k0-1,m,p0)+m*I+log(t*sqrt(2*pi*m*v)))
    assert abs(rel-1)>.1 and abs(rel-t/(1-exp(-t)))<.02;n['beyond_scope_fixed_t_disproof_control']+=1
    for d in (31,64,127):
        for i in range(-10,30):
            for j in range(0,d+1,3):
                a=Q(5*i+2,5*d);w=Q(j,d); ids=[k for k in range(d) if (Q(k,d)-a)%1<w]
                one=Q(len(ids),d); assert abs(one-w)<=Q(1,d)
                marked=sum(cmath.exp(2j*pi*k/d) for k in ids)/d
                exact=cmath.exp(2j*pi*float(a))*(cmath.exp(2j*pi*float(w))-1)/(2j*pi)
                assert abs(marked-exact)<=(2+2*pi)/d;n['circular_arc_oriented_quadratures']+=1
    for t in ('.005','.03','-.02'):
        for y in ('-0.03','0','0.04'):
            z=mp.mpc(t,y); M=mp.matrix([[mp.exp(z),2],[3,2*mp.exp(-z)]]); tr=sum(M[i,i] for i in range(2)); det=mp.det(M); root=mp.sqrt(tr**2-4*det); lam=(tr+root)/2; other=(tr-root)/2;assert abs(other/lam)<.7
            for m in (3,7,18,60):
                P=M**m;actual=sum(P[i,i] for i in range(2));err=(actual-lam**m)/other**m;assert abs(err-1)<mp.mpf('1e-40');n['complex_analytic_leading_coefficient_one_controls']+=1
    return {'status':'PASS','coverage':dict(n),'max_relative_moderate_error_in_claimed_units':round(float(worst),6),'fixed_t_countercontrol_ratio':round(float(rel),6),'scope':'independent synthetic controls, not true asymptotic W6 computation'}

if __name__=='__main__':print(json.dumps(controls(),sort_keys=True))
