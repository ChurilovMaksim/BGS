#!/usr/bin/env python3
"""Finite arithmetic controls for the sharpness and bandwidth balancing, not the analytic theorem."""
from fractions import Fraction as Q
import json,mpmath as mp
def ck(v,s):
    if not v:raise ArithmeticError(s)
def run():
    mp.mp.dps=150;p=q=1;rows=[]
    for k in range(10):
        d=p*p-2*q*q;ck(abs(d)==1,'primitive near-root frequency');t=mp.mpf(p)/q-mp.sqrt(2);h=(q,-p);norm=mp.sqrt(p*p+q*q);ck(abs(q*(mp.sqrt(2)+t)-p)<mp.mpf('1e-125'),'Pell resonance');ratio=1/(norm*mp.sqrt(abs(t)));ck(mp.mpf('.7')<ratio<mp.mpf('1.3'),'fixed positive rescaled Wasserstein obstruction');rows.append(dict(k=k,p=p,q=q,pell_norm=d,t=mp.nstr(t,12),distance_lower_over_sqrt_abs_t=mp.nstr(ratio,12)));p,q=p+2*q,p+q
    # Verify the moving-residue geometric estimate along several nonresonant scalar angles independent of δ=0, against rational exponents and high-precision sums.
    errs=[]
    for n in (71,113,313,997):
        for m in (1,3,7,17):
            X=n*m+m//2;a=1;h=Q(m+2,17003);ang=mp.mpf(h.numerator)/h.denominator;N=list(range(a,X+1,m));v=mp.fsum(mp.expj(t*ang) for t in N)/len(N);root=mp.expj(m*ang);f=mp.expj(a*ang)*(1-root**len(N))/(1-root)/len(N);ck(abs(f-v)<mp.mpf('1e-142') and abs(v)<=min(mp.mpf(1)+mp.mpf('1e-140'),mp.mpf(5)/(X*ang)),'progression denominator M cancels geometric denominator in small-angle regime');errs.append(abs(f-v))
    return dict(pell_counterexample='A(t)=t(sqrt(2)+t,1), h=(q,-p), t=p/q−sqrt(2)',pell_cases=rows,progression_controls=len(errs),max_geometric_identity_residual=mp.nstr(max(errs),8))
if __name__=='__main__':print(json.dumps(run(),indent=2))
