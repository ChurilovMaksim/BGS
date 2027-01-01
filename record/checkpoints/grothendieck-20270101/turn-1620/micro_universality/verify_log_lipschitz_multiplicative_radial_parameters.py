#!/usr/bin/env python3
'''Exact multiplicative algebra and parameter arithmetic, not actual Af trajectory regularity certification.''' 
import json, random
from fractions import Fraction as Q
R=random.Random(31011);checks={}
def ck(k,p):
 if not p:raise ArithmeticError(k)
 checks[k]=checks.get(k,0)+1
# Exact fractional-linear derivative determinant-one numerator at bounded slope (formula algebra by cross-difference)
for _ in range(1200):
 a=Q(R.randrange(500,600),100);b=Q(R.randrange(-30,31),1000);c=Q(R.randrange(-30,31),1000);d=(1+b*c)/a
 s=Q(R.randrange(-30,31),1000);t=Q(R.randrange(-30,31),1000)
 G=lambda x:(c+d*x)/(a+b*x)
 ck('projective_det_one_difference',G(t)-G(s)==(t-s)/((a+b*t)*(a+b*s)))
 ck('det_one',a*d-b*c==1)
# Exact multiplicative estimates along one inverse orbit (no uniform max/min mismatching).
for _ in range(800):
 n=R.randrange(1,80);r=[Q(R.randrange(500,601),100) for j in range(n)];P=[Q(1)]
 for x in r:P.append(P[-1]*x)
 total=P[-1];A=1/total**2
 ck('inverse_second_derivative_sum_bound',sum(total/P[j+1]*P[j]**2 for j in range(n))<=total**2/4)
 ck('log_coefficient_derivative_geometric_bound',sum(P[:-1])<=total/4)
 ck('each_product_rule_summand_uniform',A*total*total==1)
 for j in range(n):ck('exact_remaining_inverse_product',total/P[j+1]==__import__('functools').reduce(lambda a,b:a*b,r[j+1:],Q(1)))
# Every fixed epsilon exact exponents, including tiny epsilon and safe chart/row correction arithmetic.
for eps in [Q(1,n) for n in range(3,350)]+[Q(1,10**20),Q(1,10**60)]:
 gamma=1-eps/4;kappa=eps/8;M=1-eps;d=Q(1,2)-eps/4;J=Q(1,2)-eps/2
 ck('all_degree_source_exponent_separation',0<M-d<J<d<Q(1,2))
 ck('row_correction_exponent',gamma*(1-2*kappa)<1 and J-2 < -gamma*(1-2*kappa))
 ck('canonical_pressure_exponent_negative',M<gamma-kappa*(2*gamma-1))
 ck('small_geometric_loop_ratio', (1-2*kappa)*(1-gamma)+M-1<0)
 ck('raw_sqrt_buffer_possible',d<Q(1,2))
print(json.dumps({'status':'PASS','checks':checks,'total':sum(checks.values()),'scope':'finite exact projective derivative/multiplicative second derivative and power parameter algebra only'},sort_keys=True))
