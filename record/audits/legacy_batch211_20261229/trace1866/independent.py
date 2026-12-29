from fractions import Fraction as F
from collections import Counter
from math import gcd
import argparse
arg=argparse.ArgumentParser()
arg.add_argument('--false-hightail',action='store_true')
arg.add_argument('--false-finite-envelope',action='store_true')
arg.add_argument('--false-children',action='store_true')
arg.add_argument('--wrong-cutoff',action='store_true')
a=arg.parse_args(); C=Counter()
def ck(k,p):
 if not p:raise ArithmeticError(k)
 C[k]+=1
# Exact nonnative simple half-cell comparison spectra. For any rho>1
# choose L with rho**L>41 and q=least 41-power >=Ln.  q=Theta(n).
# Angles 2*pi*h/q + pi*(j-(M+1)/2)/(q*M) with M=N/q.
# Low m<q traces vanish by geometric sum, all m not multiples q vanish.
# At m=q, |p_q|=q/sin(pi/(2*M)) >= 2*N/pi > N/2.
# Undeflated half-cell sums contain M simple labels; unfolded spacing 1/2.
for rho in [F(101,100),F(11,10),F(3,2),F(2),F(12,5)]:
 L=1
 while rho**L<=41:L+=1
 for n in range(6,65):
  N=41**n;K=n
  q=1
  while q<L*n:q*=41
  M=N//q
  ck('power_clock_divides',N%q==0)
  ck('clock_above_cutoff',q>K)
  ck('clock_comparable_n',L*n<=q<41*L*n)
  ck('clock_beyond_cap',rho**(L*n)>N)
  ck('simple_spacing',M>1 and F(N,2*q*M)==F(1,2))
  # Lower T from a single q-clock; upper from all multiples and zeta(2)<2.
  lower=F(N*N,4*q*q);upper=F(2*N*N,q*q)
  ck('tail_sandwich',0<lower<upper)
  ck('cap_sharp_nonpolylog',lower>n*n)
  if a.false_hightail:ck('false_cap_to_hightail',lower<n*n)
  if a.wrong_cutoff:ck('wrong_cutoff',q<=K)
# Exact finite geometric sum grouping: when q∤m, all roots in subgroup
# appear equally often, so sum zero by root-of-unity identity.
for q in [3,5,9,41,81]:
 for m in range(1,2*q+1):
  freq=Counter((h*m)%q for h in range(q))
  d=gcd(m,q)
  ck('roots_uniform_on_subgroup',freq=={d*k:d for k in range(q//d)})
  ck('root_singleton_if_multiple',(len(freq)==1)==(m%q==0))
# Positive tail dyadic block sum equivalence (each block lower m=M, upper 2M).
for K in range(1,81):
 for j in range(8):
  M=2**j*(K+1); A=0;T=F(0)
  for m in range(M,min(M+200,2*M)):
   value=(m*m+11*m+13)%83
   A+=value;T+=F(value,m*m)
  ck('dyadic_block',F(A,4*M*M)<=T<=F(A,M*M))
# The exact error upper at the first excluded level is not small (upper
# envelope only, not actual lower bound on T(U)).
for n in range(1,34):
 N=41**n;delta=F(2*N,10**80)
 ceil=(2*delta.denominator+delta.numerator-1)//delta.numerator
 exact_bound=N*N*(ceil*delta**2+F(4,ceil))
 ck('perturbation_error_envelope',exact_bound<=5*N*N*delta)
 ck('growth_factor_41_cubed',5*(41*N)**2*(41*delta)==5*N*N*delta*41**3)
 if n>=17:
  ck('finite_envelope_unusable',5*N*N*delta>n*n)
  if a.false_finite_envelope:ck('false_finite_extension',5*N*N*delta<n*n)
if a.false_children:ck('false_downstream_reference',False)
print(dict(C),sum(C.values()))
