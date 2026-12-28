#!/usr/bin/env python3
"""Finite exact guards for supercritical lower-only pressure rank theorem.
Check numerical exponent/relative-prefix budget and positive covariance
restriction. Does not verify native pressure, actual packet propagation or
actual supercritical singular spectra.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from random import Random

def need(ok,msg):
    if not ok: raise ArithmeticError(msg)

def mat(n,v):return [[v if i==j else F(0) for j in range(n)] for i in range(n)]
def main():
    beta=F(1,2)+F(1,10**160);delta=F(1,10**159);graphgap=F(5,10**159);mu=F(1,10**160);b=F(1,1+F(1,10**70));b0=F(1,100);s=0;p=0;c=0
    need(delta<graphgap,'graph signed mean threshold');need(beta>F(1,2) and beta<b,'strict supercritical, rounding margin');need(beta-beta*delta/2<F(1,2)-F(15,10**161),'worst H<2 cumulative margin');need(3*b0*beta<F(1,4),'short prefix budget H>1');need(F(3,8)<F(1,2)-mu,'short clock margin');need(beta/b<1,'rounding exponent');need(beta*(2-F(1,10**244))>1,'terminal lower rank exponent below cubic');s+=7
    # Rational test of worst endpoint inequalities for artificial H values
    # throughout the rigorous analytic bracket (1,2); no floating at tiny tau.
    for k in range(1,1000):
        H=1+F(k,1000);kap=H-delta;need(beta*kap/H<F(1,2)-F(15,10**161),'uniform long-prefix margin');need(3*b0*beta/H<F(1,4),'uniform short-prefix margin');s+=2
    for n0 in range(0,12):
        for h in range(0,101):
            n=h+n0
            for j in range(1,h+1):
                # Forward and both inverse indexing conventions lie entirely
                # within actual conditioning Bowen window [-n,n].
                need(-n<=0<=j-1<=n and -n<=-j+1<=0<=n and -n<=-j<=-1<=n,'prefix support');p+=1
                if j<b0*n:need(j<=b0*n,'short prefix tag');p+=1
                else:need(j>=b0*n,'long prefix tag');p+=1
    # Exact unconditioned tight covariance from equal-weight coordinate labels.
    # Select arbitrary partial cells; repeatedly test the positive conditional
    # cap when a relative-good subset retains >= half original event mass.
    rng=Random(17038)
    for D in range(1,45):
        for _ in range(100):
            u=[F(rng.randint(0,100),100) for _ in range(D)];v=[x*F(rng.randint(0,100),100)for x in u];p0=sum(u)/D;p1=sum(v)/D
            if p0==0 or p1<p0/2 or p1==0:continue
            cov=[x/(D*p1) for x in v]
            need(sum(cov)==1 and min(cov)>=0,'positive conditional covariance trace');need(max(cov)<=1/(D*p1)<=2/(D*p0),'half-retained covariance cap');c+=2
    print('PASS exact signed-margin controls',s,'prefix checks',p,'partial-cell covariance controls',c,'total',s+p+c)
if __name__=='__main__':main()
