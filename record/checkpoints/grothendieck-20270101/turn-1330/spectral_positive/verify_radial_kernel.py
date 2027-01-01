import numpy as np
from scipy.integrate import quad
from scipy.special import roots_laguerre
import json, math
# Integrate exact beta kernel in log variables b,c, then compare with closed limiting coefficient.
# Use w=(b+c)/2,z=(b-c)/2, z=w*y, y∈[0,1] and Jacobian 4w.
# Gauss-Legendre on y; quadrature in w via x=sqrt(w), to resolve stretched tails.
from numpy.polynomial.legendre import leggauss
Y,W=leggauss(70); Y=(1+Y)/2; W=W/2

def kernel(N,s,m):
    p=((N-1)/(2*N))**2*math.exp(s)
    def ff(x):
        w=x*x; z=w*Y
        # cosh eta -1, avoiding cancellation
        u=w/N; v=z/N; a=s/N
        if u>660: return 0.
        chm1=2*np.sinh(a/2)**2 + np.sinh(a)*np.expm1(u) + np.exp(-a)*2*np.sinh(v/2)**2
        eta=2*np.arcsinh(np.sqrt(chm1/2))
        J=8*x**3
        return J*np.dot(W,np.exp(u-(N+2*m)*eta))
    ans,err=quad(ff,0,np.inf,epsabs=2e-8,epsrel=2e-8,limit=250)
    return p*ans

def limit(s,t): return math.exp(-2*s*t)*((1+2*t)**-2+2/s*(1+2*t)**-3)

results=[]
for s in [.3,1.,2.]:
  for t in [0.,.5,2.]:
    row={'s':s,'t':t,'limit':limit(s,t),'finite':[]}
    for N in [101,1001,10001]:
      m=round(N*t); a=kernel(N,s,m); l=limit(s,m/N)
      row['finite'].append([N,m,a,abs(a-l)/l])
    results.append(row)
    assert row['finite'][-1][-1] < .003, row
    assert row['finite'][-1][-1] < row['finite'][0][-1], row
for s in [.15,.3,1.,2.,5.]:
    ans=quad(lambda t:limit(s,t),0,np.inf,epsabs=1e-10)[0]
    assert abs(ans-1/(2*s)) <1e-9
with open('verify_radial_kernel.json','w') as f: json.dump({'cases':results,'haar_kernel_integrals':5,'status':'PASS'},f,indent=2)
