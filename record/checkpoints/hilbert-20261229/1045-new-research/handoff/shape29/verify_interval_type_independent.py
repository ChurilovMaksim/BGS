"""Positive-simplex moments versus all coefficients of the independently specified type."""
if not __debug__:raise RuntimeError('optimized Python prohibited')
from math import comb,factorial as F
from fractions import Fraction as Q
import json
def positive(j,s,p):
 # Expand (sum (G-c)_+)^p then integrate each multinomial of selected positive gaps.
 c=1-s
 return Q(F(p)*F(j-1),F(p+j-1))/s**j*sum(comb(j,h)*comb(p-1,h-1)*max(Q(0),1-h*c)**(j+p-1) for h in range(1,min(j,p)+1))
def signed(j,s,p):
 c=1-s;k=p-1; a0=max(Q(0),1-j*c)**(k+j)
 for h in range(1,j):
  term=Q(comb(j,h)*F(j-1)*F(h+k),F(h-1)*F(k+j))
  a0+=term*sum((-1)**a*comb(j-h,a)*max(Q(0),1-(h+a)*c)**(k+j) for a in range(j-h+1))
 return a0/s**j
n=b=0
for j in range(2,11):
 for p in (1,2,3,4,7,10,14):
  for den in range(3,14):
   for i in range(1,den):
    s=Q(i,den);moment=positive(j,s,p)
    assert moment==signed(j,s,p)
    if s<=Q(1,2):
     assert moment==s**(p-1)*Q(F(p)*F(j),F(j+p-1))
     b+=1
    n+=1
print(json.dumps({'Dirichlet_all_positive_closed_form_vs_spectral_type_moments':n,'exact_sparse_mask_beta_shape_moments':b},indent=2))
