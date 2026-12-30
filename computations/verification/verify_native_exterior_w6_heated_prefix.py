if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
#!/usr/bin/env python3
"""Finite exact arithmetic controls. No analytic W6 remainder claim is tested exactly."""
from fractions import Fraction as F
from collections import Counter
import json
from itertools import product
from functools import reduce

counts=Counter()
def req(ok,tag):
    if not ok: raise ArithmeticError(tag)
    counts[tag]+=1

def conv(a,b,M):
    h=[F(0)]*(M+1)
    for i,x in enumerate(a):
        if x and i<=M:
            for j,y in enumerate(b[:M+1-i]):
                if y: h[i+j]+=x*y
    return h

def raw(D,x,M):
    num=[X*x**k for k,X in enumerate(D)]
    den=[X/x**k for k,X in enumerate(D)]
    ans=[]
    for m in range(M+1):
        ans.append((num[m] if m<len(num) else 0)-sum(den[k]*ans[m-k] for k in range(1,min(m,len(den)-1)+1)))
    return ans

for N in range(2,27):
    for u in (F(4,3),F(6,5),F(2),F(N+1,N)):
        q=u*u; v=q+1/q-2; B0=q**-N; H=3*N
        r=[F(1)]
        for m in range(1,H+1):
            vnum=-2 if m==1 else (1 if m==2 else 0)
            r.append(vnum+(q+1/q)*r[-1]-(r[-2] if m>1 else 0))
            K=(q**m-q**(-m))/(q-1/q)
            req(r[m]==v*K,'reference_rational_generating_profile')
            req(sum(F(m-k)*r[k] for k in range(1,m))==K-m,'prefix_green_telescoping')
            req(m+B0*r[m]/v-sum(F(m-k)*B0*r[k] for k in range(m))==m,'finite_prefix_reference_ramp')
        L=(5*N+3)//4; H1=(7*N)//4
        req(sum(r[m] for m in range(L,H1+1))==(q**(H1+1)-q**L+q**(-H1)-q**(1-L))/(q+1),'interval_mass_geometric')

# Whole exterior one-shore coefficients by direct determinant polynomial vs a labeled
# primitive-vector enumeration. Synthetic exact unitary cycle spectra, not W6 hyperbolicity.
for cycles in [((1,1),(1,-1)),((1,-1),(2,1),(3,-1)),((2,1),(2,-1),(1,1)),((1,1),(1,1),(1,-1)),((1,-1),(3,1),(4,1))]:
    N=sum(d for d,_ in cycles); M=2*N+4
    D=[F(1)]
    for d,sg in cycles:
        dk=[F(1)]+[F(0)]*(d-1)+[F(-sg)]
        D=conv(D,dk,len(D)-1+d)
    for x in (F(6,5),F(4,3),F(3,2)):
        pref=x**(-2*N);dB=x*x+x**(-2)-2
        R=raw(D,x,M); matched=[F(0)]*(M+1); allc=[F(0)]*(M+1)
        for ns in product(*(range(M//d+1) for d,_ in cycles)):
            m=sum(n*d for n,(d,sg) in zip(ns,cycles))
            if m>M: continue
            c=F(1)
            for n,(d,sg) in zip(ns,cycles):
                if n: c*=(sg/x**d)**(n-1)*sg*(x**(-d)-x**d)
            matched[m]+=pref*c*c;allc[m]+=c
        b=[pref*c*c for c in R];j=[b[k]-matched[k] for k in range(M+1)]
        req(allc==R,'actual_labeled_vector_sum_vs_determinant')
        req(matched[0]==b[0]==pref,'matching_zero_degree')
        req(sum(b)<=1 and sum(k*b[k] for k in range(M+1))<=N,'truncated_blashke_mass_degree_mean')
        for m in range(1,M+1):
            heat=m+b[m]/dB-sum((m-k)*b[k] for k in range(m))
            mat=m+matched[m]/dB-sum((m-k)*matched[k] for k in range(m))
            res=j[m]/dB-sum((m-k)*j[k] for k in range(m))
            req(heat==mat+res,'complete_unmatched_prefix_identity')
            req(0<=heat<=N+b[m]/dB,'degree_mean_upper_on_true_heat')
        req(sum(b[(5*N+3)//4:])<=F(4,5),'genuine_excess_probability_cap')
        def w(m):return 16*max(F(0),1-4*abs(F(m,N)-F(3,2)))**2
        heatband=sum(w(m)*(m+b[m]/dB-sum((m-k)*b[k] for k in range(m))) for m in range(1,M+1))/N**2
        req(heatband<=sum(w(m) for m in range(1,M+1))/N+F(64,5)/(N*N*dB),'finite_exact_canonical_positive_bound')

# Convolution exponential infinity norm estimate, signed errors not replaced by scalar evaluation.
for k in range(1,151):
    M=14;r=[F(0)]+[F(((k*j+j*j)%9)-4,500) for j in range(1,M+1)]
    delta=sum(abs(x) for x in r);lim=max(abs(x) for x in r)/(1-delta)
    exp=[F(1)]
    for n in range(1,M+1):exp.append(sum(j*r[j]*exp[n-j] for j in range(1,n+1))/n)
    req(max(abs(x) for x in exp[1:])<=lim,'convolution_log_error_bound')
    base=[F(1)]+[F(1,(j+1)**2) for j in range(1,M+1)]
    exp[0]-=1
    req(max(abs(x) for x in conv(exp,base,M))<=lim*sum(base),'convolution_coefficient_profile_bound')

# Positive part time-average, exact rearranged rational weights for sparse bin quadrature.
for a,b in [(F(5,4),F(7,4)),(F(6,5),F(9,5)),(F(3,2),F(5,2))]:
    for T in (2,4,10,20):
        req((1/(a*T)-1/(2*b*T))/a**2/T==(1/a-1/(2*b))/(a*a*T*T),'common_height_change_of_variable')
req(-F(4,3)+F(64,5*100)==-F(452,375),'canonical_beta10_certificate')
req(F(64,5)/F(4,3)==F(48,5),'canonical_negativity_threshold')
print(json.dumps({'scope':'finite exact rational primitive-marked cycle fixtures, formal convolutions, Green/height and probability controls; not a verification of native W6 analytic remainder','checks':dict(counts),'total':sum(counts.values())},sort_keys=True))
