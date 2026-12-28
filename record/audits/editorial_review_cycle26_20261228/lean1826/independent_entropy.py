#!/usr/bin/env python3
"""Independent finite arithmetic/diagnostic checks for TRACE1826's new scalar constituents.

Exact Fraction tests are exact; Decimal logarithm/power tests are high precision
diagnostics, not proofs of the real inequalities (the Lean module proves them).
No actual hard-monitor spectrum or asymptotic result is inferred.
"""
from fractions import Fraction as F
from decimal import Decimal as D, localcontext
import random

def require(ok, msg):
    if not ok: raise RuntimeError(msg)

def d(x):
    if isinstance(x,F):return D(x.numerator)/D(x.denominator)
    return D(x)

def le(a,b):
    # Only for independent high-precision diagnostics, never for formal claims.
    return a<=b+D('1e-65')*(1+abs(a)+abs(b))

def eq(a,b):
    return le(a,b) and le(b,a)

rng=random.Random(1826)
count=0; jensen_exact=0; normalized_exact=0; moments_exact=0; thresholds=0
entropy_cases=0; quantile_cases=0; slope_cases=0
with localcontext() as ctx:
    ctx.prec=90
    for n in [1,2,3,7,17,41]:
      for trial in range(20):
        x=sorted([F(rng.randint(1,1000),1000) for _ in range(n)],reverse=True)
        S=sum(x); p=[z/S for z in x]
        require(sum(p)==1,'normalization')
        y=[F(rng.randint(1,100),rng.randint(1,100)) for _ in range(n)]
        M=sum(a*b for a,b in zip(p,y))
        require(sum(a*(b/M-1) for a,b in zip(p,y)) == 0,'weighted log tangent cancellation')
        jensen_exact+=1
        for q in [1,2,3,5]:
          require(sum(z**q for z in p)==sum(z**q for z in x)/S**q,'exact moment normalization')
          normalized_exact+=1
        k=max(1,n//2); g=max(1,k//2)
        bulk=x[:k]; tail=x[k:]; near=x[:g]
        floor=min(near); e=max(tail,default=F(0))
        for q in [1,2,3,5]:
          raw=sum(z**q for z in x)
          require(g*floor**q<=raw<=k+len(tail)*e**q,'separate-band power split')
          moments_exact+=1
        threshold=floor
        # Lower is the known near band, upper must use an actual strict threshold.
        require(g<=sum(z>=threshold for z in x),'threshold lower')
        if not tail or e<threshold: require(sum(z>=threshold for z in x)<=k,'threshold upper');thresholds+=1
        pp=list(map(d,p)); xx=list(map(d,x)); SS=d(S); RR=D(n+1)/2
        H=-sum(z*z.ln() for z in pp)
        q2=sum(z*z for z in pp); qh=sum(z.sqrt() for z in pp)
        require(le(-q2.ln(),H) and le(H,2*qh.ln()),'entropy sandwich')
        cc=SS/(2*RR); C2=2*sum(z*z for z in xx)/RR; Ch=2*sum(z.sqrt() for z in xx)/RR
        require(le(RR.ln()-(C2/cc**2).ln(),H) and le(H,RR.ln()+2*(Ch/cc.sqrt()).ln()),'order-one raw comparability')
        c0=max(xx)/2; C1=2*SS/RR
        Hinf=-(max(pp)).ln()
        require(le(RR.ln()+cc.ln(),Hinf) and le(Hinf,RR.ln()+C1.ln()-c0.ln()),'min entropy comparability')
        for q in map(D,['0.125','0.5','0.9','1.1','2','5']):
          mq=sum(z**q for z in xx)
          pm=sum(z**q for z in pp)
          require(eq(pm,mq/SS**q),'real normalized moment')
          Hq=pm.ln()/(1-q)
          require(eq(Hq,(mq.ln()-q*SS.ln())/(1-q)),'nonunit order identity')
          cq=mq/(2*RR); Cq=2*mq/RR
          bound=(max(abs(cq.ln()),abs(Cq.ln()))+q*max(abs(cc.ln()),abs(C1.ln())))/abs(1-q)
          require(le(abs(Hq-RR.ln()),bound),'renyi comparability abs')
          entropy_cases+=1
        # Weighted logarithm inequalities also tested independently at positive
        # non-entropy arguments; exact cancellation above tests proof interface.
        lhs=sum(a*d(b).ln() for a,b in zip(pp,y))
        require(le(lhs,d(M).ln()),'weighted log upper')
        quantile_cases+=1
        count+=1
    lam=D(3)+2*D(2).sqrt(); dim=D('1.999')
    for n in [1,2,3,5,10,20]:
      for h in [1,2,4,7]:
        NN=D(41)**n; Hh=D(h); R=NN**4*lam**(-Hh*dim)
        for delta in [D('-0.7'),D(0),D('0.7')]:
          ent=R.ln()+delta
          slope=(4*NN.ln()-ent)/(Hh*lam.ln())
          require(le(abs(slope-dim),D('0.7')/(Hh*lam.ln())),'quantitative pressure slope')
          slope_cases+=1
    # Negative controls: different high subset and upper bulk are essential.
    v=[F(9,10),F(1,10),F(1,1000000)]
    require(v[1]<F(1,2),'false all-bulk near-one assumption should fail')
    # q=0/rank cannot follow positive-order control: small positive tail has
    # tiny fixed q=1/2 moment while support cardinality remains large.
    tails=10000;eps=F(1,10**30)
    require(tails*F(1,10**15)<F(1,10**10),'positive square-root tail small')
    require(tails+1>1000,'rank remains large')
    # Reverse Jensen is false at nonconstant arguments.
    require((D(1).ln()+D(3).ln())/2 < D(2).ln(),'reverse Jensen negative control')
print(f'PASS {count} deterministic positive spectra; {jensen_exact} exact rational tangent cancellations; {normalized_exact} exact integer moment normalizations; {moments_exact} exact separate-band moment bounds; {thresholds} strict upper threshold checks')
print(f'PASS high-precision diagnostics: {entropy_cases} real positive nonunit-order entropy identities/bounds; {quantile_cases} weighted-log and order-one/min-entropy cases; {slope_cases} artificial pressure-slope bounds')
print('PASS 3 negative controls (different near/bulk bands, q=0 rank obstruction, reverse Jensen); diagnostics are independent of the Lean proof, no actual native spectrum tested')
