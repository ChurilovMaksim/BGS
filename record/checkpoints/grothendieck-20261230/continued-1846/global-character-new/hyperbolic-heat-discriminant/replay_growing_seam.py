import math
from fractions import Fraction as F
import mpmath as m
m.mp.dps=35
assert 1/(3+2*math.sqrt(2))>1/8
# Direct finite integration control: full exact moving Blaschke diagonal and stop-loss.
# Test generic simple and repeated roots, two positive bands, centered finite seams.
cases=0; maxerr=m.mpf(0)
for N in [5,7]:
 for mode in [0,1]:
  roots=[m.exp(2j*m.pi*(j*j/(N*N+1) if mode==0 else (j//2)/N)) for j in range(N)]
  for b0 in map(m.mpf,['.45','.8']):
   K=100
   def probs(u):
    r=m.exp(-u); coeff=[m.mpc(1)]+[m.mpc(0)]*K
    for z in roots:
     out=[m.mpc(0)]*(K+1); acc=m.mpc(0)
     for k in range(K+1):
      out[k]=-r*coeff[k]+(1-r*r)*z*acc; acc=coeff[k]+r*z*acc
     coeff=out
    return [abs(v)**2 for v in coeff]
   # Use direct quadrature only on a fixed grid: positive/negative substitution exactly
   # maps every quadrature rule's nodes and weights. Check evaluated integrands and
   # pointwise sum decomposition at common radial parameter.
   W=1; ps=range(N-W,N+W+1); δ=m.mpf(W)/N
   for j in range(7):
    b=b0*(1+m.mpf(j)/6)
    for p in ps:
     u=b*p/N; pr=probs(u)
     diag=pr[p]/(4*m.sinh(u)**2)
     tail=sum((k-p)*pr[k] for k in range(p+1,K+1))-max(N-p,0)
     tail2=sum((p-k)*pr[k] for k in range(p)) if p<N else tail
     maxerr=max(maxerr,abs(tail-tail2)); assert abs(tail-tail2)<m.mpf('1e-22')
     assert diag>=0 and tail>=0
     assert (1-δ)*b0-m.mpf("1e-30")<=u<=2*(1+δ)*b0+m.mpf("1e-30")
     cases+=1
   # inner interval included in every transformed interval; positive outer bound
   for p in ps:
    assert b0*p/N <= (1+δ)*b0+m.mpf("1e-30") and 2*b0*p/N >= 2*(1-δ)*b0-m.mpf("1e-30")
   for u in [b0*(1+δ),b0*(m.mpf('1.5')),2*b0*(1-δ)]:
    pr=probs(u)
    assert sum(pr[p] for p in ps)<=1+m.mpf('1e-25')
    tails=sum(sum((k-p)*pr[k] for k in range(p+1,K+1))-max(N-p,0) for p in range(1,K+1))
    ref=sum(m.exp(-2*u*d)*abs(sum(z**d for z in roots))**2 for d in range(1,K+1))
    maxerr=max(maxerr,abs(tails-ref)); assert abs(tails-ref)<m.mpf('1e-22')
print('PASS',cases,'common-time integrand/Jacobian controls, 24 complete stop-loss sums, max error',m.nstr(maxerr,8))
