#!/usr/bin/env python3
import json, math,itertools
from fractions import Fraction as Q
from pathlib import Path
# Exact 8-cycle class count for pi=(01)(23)(45)(67).
k=8;pi=tuple(i^1 for i in range(k));count=0
for order in itertools.permutations(range(1,k)):
    cyc=(0,)+order;sig=[0]*k
    for a,b in zip(cyc,cyc[1:]+cyc[:1]):sig[a]=b
    tau=[sig[pi[i]] for i in range(k)]
    seen={0};x=tau[0]
    while x not in seen:seen.add(x);x=tau[x]
    if len(seen)==k:count+=1
assert count==1008
# # relative involutions / 8! times number full-cycle pairs /pi times 4! colors.
factor=Q(math.factorial(k),2**4*math.factorial(4))*count*math.factorial(4)/math.factorial(k)
assert factor==63==Q(math.factorial(7),80)
# Beta integral of (1-2x)^4 =1/5 exact rational.
beta=sum(Q(math.comb(4,j)*(-2)**j,j+1) for j in range(5));assert beta==Q(1,5)
# Stable threshold masks across r including mixed bare derivative.
checks=0
for r in range(1,31):
    if r%7==0:continue
    b=Q(7,4);k0=(4*r)//7
    e=min((1-Q(k0)*b/r)/4,(b-Q(r,k0+1))/2,b/(2*(r+1)),Q(1,10))
    assert e>0
    for p in (b-e,b-e/2,b):
        d=p/r;g=b-p
        assert d>g and k0*d<1-2*g and (k0+1)*d>1
        v0=sum((-1)**(a+b1)*math.comb(r,a)*math.comb(r,b1) for a in range(r+1) for b1 in range(r+1) if a+b1<=k0)
        v12=sum((-1)**(a+b1)*math.comb(r,a)*math.comb(r,b1)*a*b1 for a in range(r+1) for b1 in range(r+1) if a+b1<=k0)*d*d
        assert v0==(-1)**k0*math.comb(2*r-1,k0)
        expected=d*d*r*r*(-1)**(k0-2)*math.comb(2*r-3,k0-2) if k0>=2 else 0
        assert v12==expected
        checks+=1
beta_threshold=Q(63,100)
capacity_exp=Q(5,2)*(1-beta_threshold)
terminal_exp=3*beta_threshold-2
assert capacity_exp<1 and terminal_exp<0
out={'status':'PASS','fixed_relative_2_2_2_2_upper_8_cycles':count,'exact_color_label_factor':str(factor),'beta_integral':str(beta),'stable_equal_period_mask_controls':checks,'capacity_per_color_N_exponent':str(capacity_exp),'terminal_bare_N_exponent':str(terminal_exp),'scope':'exact class/clock normalization and stable mask algebra, physical tiny-square and flight transfer inputs from verified sources'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
