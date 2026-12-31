import numpy as np
import sympy as sp
from scipy.optimize import linprog
import math
assert __debug__
rng=np.random.default_rng(20261231)
t=sp.symbols('t');cnt=0
for mu,lam in [(5,6),(6,5),(11,12),(12,11),(31,30),(30,31)]:
 assert mu*mu>lam and mu!=lam
 for M in range(1,13):
  coeff=sp.symbols('a1:'+str(M+1));P=sum(a*t**j for j,a in enumerate(coeff,1));Q=sp.Poly(P.subs(t,mu*t)-lam*P,t)
  sol=sp.solve(Q.all_coeffs(),coeff,dict=True);assert sol==[{a:0 for a in coeff}]
  cnt+=1
print('PASS exact polynomial periodic-scaling obstructions',cnt)
# Degree-M uniform distance relative to oscillation invariant under affine coordinate/range rescaling.
# Finite Chebyshev grid tests only, not actual structural h or its uniform positive minimum.
def relerr(x,y,M):
 # normalize domain; affine coordinate change and range increments then do linear programming
 z=2*(x-x[0])/(x[-1]-x[0])-1;scale=y.max()-y.min();yy=(y-y.min())/scale
 V=np.vstack([z**j for j in range(M+1)]).T
 A=np.r_[np.c_[V,-np.ones(len(z))],np.c_[-V,-np.ones(len(z))]];b=np.r_[yy,-yy]
 out=linprog(np.r_[np.zeros(M+1),1],A_ub=A,b_ub=b,bounds=[(None,None)]*(M+1)+[(0,None)],method='highs');assert out.success
 return out.fun
for seed in range(10):
 x=np.linspace(-1,1,1001);y=x+.02*np.sin((seed+2)*x)+.003*np.cos((seed+4)*x)
 assert np.min(np.diff(y))>0
 for M in (1,2,3,5):
  base=relerr(x,y,M)
  a=10**rng.uniform(-5,5);b=rng.uniform(-1,1);c=10**rng.uniform(-5,5);d=rng.uniform(-1,1)
  out=relerr(a*x+b,c*y+d,M);assert abs(out-base)<1e-8
print('PASS 40 relative polynomial distance affine rescale fixtures')
# Exact sum-of-two powers uniqueness for the Pell expanding eigenvalue.
# Formal pair integer coefficients with λ²−6λ+1=0, compare positive powers.
vals=[(1,0),(0,1)]
for j in range(2,30):vals.append((-vals[-2][0]+6*vals[-1][0],-vals[-2][1]+6*vals[-1][1]))
d={}
for i in range(len(vals)):
 for j in range(i,len(vals)):
  x=tuple(a+b for a,b in zip(vals[i],vals[j]));assert x not in d or d[x]==(i,j);d[x]=(i,j)
print('PASS 465 exact two-Pell-power pair uniqueness calibration (finite)')
