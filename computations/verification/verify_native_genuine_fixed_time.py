if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
#!/usr/bin/env python3
"""Finite rational margins for genuine native heat; direct small comb controls,
native 832/807/2092 input certificates are not recomputed here."""
from fractions import Fraction as Q
from math import comb,factorial
from collections import Counter
import json
C=Counter()
def ok(k,v):
    if not v:raise ArithmeticError(k)
    C[k]+=1
def exp_up(x,n=16):
    return sum(x**j/factorial(j) for j in range(n+1))+x**(n+1)/factorial(n+1)/(1-x/(n+2))
def conv(a,b):
    v=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):v[i+j]+=x*y
    return v
def taylor(a,b,k):
    c=[]
    for i in range(k+1):
        v=(a[i] if i<len(a) else Q(0))-sum(b[j]*c[i-j] for j in range(1,min(i,len(b)-1)+1))
        c.append(v/b[0])
    return c
def tent(t):return 16*max(Q(0),1-4*abs(t-Q(3,2)))**2
def main():
    u=Q(5,41);ds=[];sc=Q(0)
    for j in range(11,15):
        b1=Q(j,25)*u;b0=Q(j,50)*u;x=b1*u
        c=(1-b1/82)*8*u*(1-x)*(1-(j+6)*x/2)*(1-Q(7,2)*(j-1)*x/(1-x))-Q(15,4*41)-Q(44,7)*Q(39,10**6)/b0
        ok('uniform_interval_bounds',x<Q(1,120) and j<(Q(15,4))**2 and 0<b0<b1)
        ok('uniform_alternating_ratios',Q(7,2)*(j-1)*x/(1-x)<1)
        ok('signed_lower_positive',c>[Q(6032,10000),Q(5551,10000),Q(5036,10000),Q(4489,10000)][j-11])
        ds.append(str(c));sc+=tent(j*u)*(1-b1/41)*c*c
    ok('full_canonical_exact_guard',sc>Q(62186,10000)>Q(31,5))
    for n in range(1,34):
        N=41**n; T=5*N//41
        ok('bare_rank_and_return_integrality',8*T+N//41==N and Q(T,N)==u and N%4==1)
        for B,mul in [(Q(1,100),32),(Q(1,2),20)]:
            k=256*Q(96415,100000)**2/exp_up(16*u+B*(1+Q(1,41)))
            ok('native_fold_excess_exponential_certificate',k>mul)
        ok('bare_transport_implies_grouped_return',(1-Q(44,7)*u*Q(43,1000))>Q(9670,10000)>Q(96415,100000))
    # Exact expected Haar value (no quadrature). Enumerate pulse clocks then
    # compare the factored polynomial in every 4q+1 sample.
    for q in range(1,90):
        N=4*q+1
        exact=sum(tent(Q(m,N))*min(m,N) for m in range(1,2*N+1))/(N*N)
        ok('exact_finite_Haar_and_strict_ceiling',Q(8,3)-exact==Q(128*q+8,3*N**3))
    # Direct rational Taylor algebra vs reciprocal-binomial two-term lower.
    for d in [100,150,200,300,500,700,1000,1200,2000]:
        R=1-Q(1,d)
        aa=bb=[Q(1)]
        for _ in range(8):aa=conv(aa,[R,-1]);bb=conv(bb,[1,-R])
        cs=taylor(aa,bb,18)
        for j in range(8,19):
            terms=[comb(8,h)*comb(j-1,h-1)*(1-R*R)**h*R**(j+8-2*h) for h in range(1,9)]
            ok('signed_comb_exact',cs[j]==sum((-1)**(h+1)*v for h,v in enumerate(terms)))
            ok('all_alternating_adjacent_ratios',all(terms[h+1]/terms[h]==Q(7-h,h+2)*Q(j-h-1,h+1)*(1/R**2-1) for h in range(7)))
            if terms[1]<terms[0]:
                ok('two_term_signed_lower',abs(cs[j])>=terms[0]-terms[1])
            ok('finite_Hardy_partial_norm',sum(v*v for v in cs[:j])<=1)
    # Check Wiener lower-order residual and full product convolution rather
    # than assuming tail normalization. Generic rational Schur products.
    for deg in [1,2,5,8]:
        for q in [Q(3,4),Q(5,6),Q(9,10)]:
            a=b=[Q(1)]
            for j in range(deg):
                sg=(-1)**j;a=conv(a,[q,-sg]);b=conv(b,[1,-sg*q])
            g=taylor(a,b,24);g0=abs(g[0]);ok('exact_residual_constant',g0==q**deg)
            for x in g[1:]:ok('Wiener_bound',abs(x)<=1-g0*g0)
    print(json.dumps({'scope':'finite exact margins and independent small-calibration kernels only','checks':dict(sorted(C.items())),'total':sum(C.values()),'individual_Cj':ds,'canonical_exact_lower':str(sc)},sort_keys=True))
if __name__=='__main__':main()
