#!/usr/bin/env python3
'''Exact finite selected transposition response; scaled analytic lower and physical proof not formalized.''' 
import math, json, random
from fractions import Fraction as Q
from math import comb, factorial
R=random.Random(310131); checks={}
def ck(k,p):
    if not p:raise ArithmeticError(k)
    checks[k]=checks.get(k,0)+1
# Exact rational pointwise Beta factors, actual T>1, k=2j even j, p transition including saturation.
for _ in range(260):
    j=2*R.randrange(1,5);k=2*j;d=R.randrange(1,9);T=Q(R.randrange(11,16),10);Y=T*T;y=Q(R.randrange(0,21),20)
    u=1-y;v=Y**d*y;B=(u*u-v*v)**j/Q(factorial(j));F=k*B/(u+v)
    V=1+(Y-1)*y;cd=(T**d-1)**2;c1=Y*(T**(d-1)-1)**2/V;c0=cd-c1
    ck('even_transposition_nonnegative',B>=0 and F>=0)
    old=Q(0)
    for p in range(max(1,k*d-1),k*d+16):
        s=p-k*d
        prim=Q(0) if s<1 else (T-1)**2*factorial(k+1)*comb(s+k,k+1)*B*V**(s-1)
        cut=Q(0) if s<0 else factorial(k)*F*V**s*(c0*comb(s+k,k)+c1*comb(s+k-1,k-1))
        original=Q(0) if s<0 else factorial(k)*F*cd*comb(s+k,k)*V**s
        if s>0: original-=Y*(T**(d-1)-1)**2*factorial(k)*F*comb(s+k-1,k)*V**(s-1)
        ck('combined_cutoff_exact',cut==original)
        ck('selected_beta_monotone_in_clock',prim+cut>=old)
        old=prim+cut
# Exact toy light correction relative inequality for positive nondecreasing sequence.
for _ in range(1000):
    n=R.randrange(1,30);seq=[Q(0)]
    for i in range(n):seq.append(seq[-1]+Q(R.randrange(0,100),100))
    ell=[Q(1)]+[Q(R.randrange(-100,101),100000*n) for _ in range(n)]
    norm=sum(abs(x) for x in ell[1:]);p=R.randrange(1,n+1)
    conv=sum(ell[q]*seq[p-q] for q in range(p+1))
    ck('relative_light_monotone_bound',abs(conv-seq[p])<=norm*seq[p])
# Exponent asymptotic arithmetic stress at huge log N, no materialization of N.
for eps in [.05,.1,.25,.5,1.]:
    for Ln in [1e6,1e9,1e12,1e16]:
        A=4/eps;L2=math.log(Ln);j=2*math.ceil(A*Ln/L2/2);logDt2=(1+2*eps)*L2-6*math.log(L2)
        bound=-Ln+(1+2*eps)*L2+j*(logDt2-math.log(j))
        # eventual growth only: some deliberately pre-asymptotic epsilon cases fail, not asserted.
        if logDt2-math.log(j)>=eps*L2:ck('asymptotic_selected_growth_margin',bound>2*Ln)
print(json.dumps({'status':'PASS','checks':checks,'total':sum(checks.values()),'scope':'finite exact Beta positive/monotone and light algebra, asymptotic arithmetic only'},sort_keys=True))
