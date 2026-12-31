"""Independent finite signed rectangle summation controls (spectral theorem analytic review separate)."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import random,json
def require(c,msg):
    if not c: raise RuntimeError(msg)
rng=random.Random(27451)
checks=0
# For f sampled on a finite grid with f(infty,y)=0, exact double differences
# plus the top edge reconstruct signed atoms, including axes and cancellations.
for _ in range(600):
    n,m=rng.randrange(1,12),rng.randrange(1,12)
    a=[[F(rng.randint(-6,6),rng.randint(1,9)) for j in range(m+1)] for i in range(n)]
    a.append([F(0)]*(m+1))
    u=[[rng.randint(-5,5) for j in range(m+1)] for i in range(n)]
    b=[[sum(u[h][k] for h in range(i+1) for k in range(j+1)) for j in range(m+1)] for i in range(n)]
    direct=sum(u[i][j]*a[i][j] for i in range(n) for j in range(m+1))
    recovered=sum(b[i][j]*(a[i+1][j+1]-a[i+1][j]-a[i][j+1]+a[i][j]) for i in range(n) for j in range(m))-sum(b[i][m]*(a[i+1][m]-a[i][m]) for i in range(n))
    require(direct==recovered,"signed Stieltjes edge")
    checks+=1
# scalar positivity pedestal and majorant comparison: signed sequence bounded below
for _ in range(900):
    n=rng.randrange(1,60); c=F(rng.randint(0,8),3); M=F(rng.randint(1,16),5)
    t=[F(rng.randint(0,40),4)-c for i in range(n)]
    g=[F(rng.randint(0,10),10) for i in range(n)]
    w=[M*s*F(rng.randint(0,10),10) for s in g]
    require(sum(w[i]*t[i] for i in range(n))<=M*sum(g[i]*t[i] for i in range(n))+c*M*n,"positive envelope")
    checks+=1
print(json.dumps({"status":"PASS","checks":checks,"scope":"exact rational signed summation-by-parts edge, positive pedestal; not analytic/native proof"}))
