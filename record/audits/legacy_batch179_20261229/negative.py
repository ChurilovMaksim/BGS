import sys
from fractions import Fraction as F
def demand(q):
 if not q:raise ArithmeticError('false scope '+sys.argv[1])
m=sys.argv[1]
if m=='seven_dense':
 N=35;h=5;v=pow(2,-1,N)
 # Actual zero bonds force a proper block-normalizing subgroup.
 cuts=[x for x in range(N) if (7*(x+v))%N==0]
 demand(len(cuts)==0)
elif m=='modulus_square':
 # In characteristic two reduction f_j=t_j^-8, conjugate is t_j^8; absolute square 1,
 # so replacing f_j² by |f_j|² produces identically zero diagonal differences.
 n=21;lam=[(2-1-1)%2 for _ in range(n)];demand(len(set(lam))==n)
elif m=='singleton_small_stripe':
 r=[0,1,-1,6,-6,7,-7,8,-8]
 demand([d for d in r if d%5==1]==[1])
elif m=='ordinary_sign_alias':
 # d=1 and f=6 give same raw matrix mod5, but ordinary signs differ.
 demand(F(1,2)+F(1,4)==F(1,4))
elif m=='rank_clock_alone':
 a,b=F(3,5),F(3,5);g=a+b-1;demand(g>0 and 2*g-b>0)
elif m=='no_mass_deficit_guard':
 N=5;mu=N-F(3,4);demand(mu>=N-F(1,2))
elif m=='no_cut_guard':
 # box centered 0 wraps across cut 0, half its mass at far seam.
 ell=F(1,10);demand(-ell/2>=0)
elif m=='fixed_low_precision_all_orders':
 T=2;k=4;demand(k-1-T<0)
else:raise ValueError(m)
raise RuntimeError('mutant accepted')
