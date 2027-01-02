import json
from fractions import Fraction as F
mx=[F(0),F(0)]; nchecks=0
for N in range(3,154):
 def w(k):
  t=F(k,N); return 16*max(F(0),1-4*abs(t-F(3,2)))**2
 for j in [0,1]:
  vals=[w(k)*F(k,N)**j for k in range(2*N+3)]
  scaled=N*sum(abs(vals[k]-2*vals[k-1]+vals[k-2]) for k in range(2,len(vals)))
  if scaled>2000: raise RuntimeError((N,j,scaled))
  mx[j]=max(mx[j],scaled);nchecks+=1
print(json.dumps({'exact_rational_second_difference_cases':nchecks,'max_scaled_bounds':[str(v) for v in mx]},sort_keys=True))
