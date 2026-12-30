#!/usr/bin/env python3
"""Finite controls for the variational (not physical) power spectrum and canonical budget."""
import os, json, math, itertools
import numpy as np
from scipy.special import logsumexp
from scipy.optimize import brentq, minimize_scalar
from collections import Counter
if not __debug__ or os.environ.get('PYTHONOPTIMIZE','') not in ('','0'):
    raise SystemExit('refuses optimization')
def check(v):
    if not v:raise AssertionError('canonical charge cutoff finite control failed')
C=Counter();L=math.log(6)
rows=[]
for vals,prob in (([-1.1,0.,.9],[9/40,1/2,11/40]),([-1.1,-.28,.44,.9],[.16,.41,.26,.17]),([-1.,1.],[.5,.5]),([-1.1,.2,.9],[.21,.66,.13])):
    g=np.array(vals);p=np.array(prob);lp=np.log(p)
    def pf(t):return logsumexp(lp+t*g)
    def mean(t):
        wt=np.exp(lp+t*g-pf(t));return np.dot(wt,g)
    def cost(t):return t*mean(t)-pf(t)
    def psi(t):return pf(t)+pf(-t)
    def delta(t):return mean(t)-mean(-t)
    def Ctilt(t):return t*delta(t)-psi(t)
    lo,hi=g.min(),g.max();a0=mean(0);var=np.dot(p,(g-a0)**2)
    if -math.log(p[0])<=L/2 or -math.log(p[-1])<=L/2: # Bernoulli symmetrical test uses its own admissible max-rate scale.
        Lam=min(L,1.3*min(-math.log(p[0]),-math.log(p[-1])))
    else:Lam=L
    tc=brentq(lambda t:Ctilt(t)-Lam/2,0,40);dc=delta(tc)
    tcmin=minimize_scalar(lambda t:(psi(t)+Lam/2)/t,bounds=(.01,30),method='bounded',options={'xatol':1e-14})
    check(abs(tcmin.fun-dc)<2e-10 and abs(Ctilt(tc)-cost(tc)-cost(-tc))<1e-12)
    qm=brentq(lambda t:cost(t)-Lam/2,-60,0);qp=brentq(lambda t:cost(t)-Lam/2,0,60)
    dmax=mean(qp)-mean(qm);check(dc<dmax-1e-5 and cost(tc)<Lam/2 and cost(-tc)<Lam/2)
    # Exhaust a simplex mesh on both shores *directly* without exponential tilting.
    n=42; comb=[np.array(z)/n for z in itertools.product(range(n+1),repeat=len(g)-1) if sum(z)<=n]
    vec=np.array([np.r_[v,1-v.sum()] for v in comb]); good=np.where(vec>1e-14,vec,1)
    J=np.sum(np.where(vec>1e-14,vec*(np.log(good)-lp),0),axis=1); mu=vec@g
    order=np.argsort(J);costs=J[order];mins=np.minimum.accumulate(mu[order])
    ind=np.searchsorted(costs,Lam/2-J+1e-12,side='right')-1
    meshmax=max(mu[ind>=0]-mins[ind[ind>=0]])
    check(meshmax<=dc+1e-12 and dc-meshmax<.07)
    C['complete_simplex_cost_pairs_screened']+=len(J)**2
    for target in np.linspace(a0,mean(qm),151)[1:-1]:
        t=brentq(lambda x:mean(x)-target,qm,0);j=cost(t)
        if Lam/4<j<Lam/2:check(0<1-2*j/Lam<.5 and 2-4*j/Lam<1); C['strictly_interior_coincident_canonical_budgets']+=1
    for d in (.1,.04,.015,.006,.003):
        t=brentq(lambda z:delta(z)-d,0,2);c=Ctilt(t)
        check(abs(c-d*d/(4*var))<.8*d**4)
        check(abs(2-2*c/Lam-(2-d*d/(2*Lam*var)))<2*d**4)
        C['pressure_curvature_and_clock_power']+=1
    # Geometric rate cap plus the explicitly realized -1.1,-0.55 midpoint when applicable.
    if abs(a0)<1e-14 and abs(lo+1.1)<1e-12:
        lowmix=p.copy()/2;lowmix[0]+=.5;kl=np.dot(lowmix,np.log(lowmix/p))
        check(abs(lowmix@g+.55)<1e-12 and kl<=(-lp[0])/2<=Lam/2 and dc>=.55)
        C['explicit_eleven_twentieths_bound']+=1
    rows.append([round(tc,7),round(dc,7),round(dmax,7)])
for q in range(2,29):
    for j in range(q+1):
        for k in range(q+1):
            # Two constrained deficit dimensions scaled in units 1/q; normalized clock estimate loses one.
            X=q-2*j;Y=q-2*k
            if 2*j<=q and 2*k<=q and 2*(j+k)>q:
                check(X>=0 and Y>=0 and X+Y<q);C['exact_rational_canonical_thresholds']+=1
print(json.dumps(dict(**C,finite_pressure_controls_tc_dc_dstar=rows,status='PASS',scope='Finite variational controls, not numerical values of the actual Anosov pressure cutoff.'),sort_keys=True,indent=2))
