#!/usr/bin/env python3
"""Directed A=2000 numerical appendix for the actual finite uncut near subtotal.

The scalar tilted tent evaluation and the normalized trace-ideal transfer are
proved in the accompanying note. This checker replays rational guards only.
"""
from fractions import Fraction as Q
from math import factorial
import json

p = 41
A = 2000
a = Q(A,2)
c = Q(999,1000)
K = c*A
Y = p**7
pi_lo = Q(157,50)
pi_hi = Q(22,7)
slope_hi = Q(327,1000)
constant_hi = Q(127,5)
caps = [(30,1345,10**12),(31,353,10**9),(32,965,10**7)]
Vfloors = [2172712406,2172481347,2114292525]
margins = [Q(61,100),Q(61,100),Q(3,100)]

def must(b,msg):
    if not b:
        raise ArithmeticError(msg)

def floor_at(x,s):
    return x.numerator*s//x.denominator

must(Q(84,10)*Q(10,82)/pi_lo<slope_hi
     and 3*Q(84,10)+8*257*Q(965,10**7)<constant_hi,
     "actual CDF upper")
must((8-8*257*Q(965,10**7))>Q(78,10)
     and Q(78,10)*(Q(10*A,82)/pi_hi-3)>Q(302,1000)*A-24,
     "actual strict interior CDF lower")
JA = Q(494,10*A*A)+Q(352,1000*A)
must(JA==Q(18835,10**8),"layer-cake bound")
L = Q(311,50)
must(sum(L**j/factorial(j) for j in range(31))>a/(4*(1-a/K)),
     "logarithmic moment guard")
must(K>a>4 and Q(1,10)**2/24<1-c and pi_hi**2/2<5,
     "core denominator constants")
moment = (Q(64,3)/(1-4/K)+256*((1+4/K)*L+1))/pi_lo

out=[]
for ix,(n,u,v) in enumerate(caps):
    N=p**n
    true_transport_cap=Q(u,v)
    R1=(16*a*a+Q(8,9)*a**3)/(pi_lo*N)
    core=4*JA/c**2*(moment+R1/(1-a/K))+2000*(moment+R1)/N
    tails=2*(256/pi_lo*(1/a+2/a**2)+(32*Y+Q(4,3)*Y**2)/(pi_lo*N)+1280/(pi_lo*Y))
    raw=256*(1+Q(4,A))*JA+(32+Q(8,3)*Y)*(constant_hi+slope_hi*Y)/N+1280*(constant_hi/Y**2+Q(654,1000*Y))
    error=core+tails+raw+Q(60,N)
    must(error<Q(662,1000),"finite aggregate error")
    total=Q(0);count=[]
    for j in (0,1):
        PP=p**(j+1);terms=[]
        for k in range((PP+3)//4,(7*PP)//20+1):
            if j and k%p==0:
                continue
            wnum=4*PP-8*abs(10*k-3*PP)
            lower=(1-Q(44,7)*true_transport_cap*k)/p**j
            must(wnum>0 and lower>0,"retained transported mark")
            terms.append((Q(wnum,PP)*lower)**2)
        count.append(len(terms));total+=sum(terms)
    must(count==[4,164] and floor_at(total,10**8)==Vfloors[ix],"clock guard changed")
    result=Q(Vfloors[ix],10**8)-16-Q(8,3)-Q(312,175)-error
    must(result>margins[ix],"strict selected positivity failed")
    out.append(dict(n=n,direct_clock_marks=count,V_floor_1e8=Vfloors[ix],
                    core_error_ceil_1e12=-floor_at(-core,10**12),
                    tail_error_ceil_1e12=-floor_at(-tails,10**12),
                    raw_far_error_ceil_1e12=-floor_at(-raw,10**12),
                    total_error_ceil_1e12=-floor_at(-error,10**12),
                    selected_lower_floor_1e12=floor_at(result,10**12)))
print(json.dumps(dict(selected_radian_radius_scaled=A,levels=out),sort_keys=True,indent=2))
