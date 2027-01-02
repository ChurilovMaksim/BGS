import math,json
from scipy.integrate import quad
from scipy.special import sici,gamma
out=[]
for alpha in [.35,.5,.75]:
 r=100.0; eps=.3;c=1-1/r;t=eps*(1-r**(-1-alpha))/(1+alpha)**2/c
 D=eps*(1+r**(-alpha))/2-(1+alpha)*t
 if not D<0: raise ValueError(D)
 C=2*gamma(1+alpha)*math.cos(math.pi*(1+alpha)/2)
 expected=2*D*C*(2*math.pi*c)**(-1-alpha)
 def residual(z):
  if z==0:return 0.
  x=z/(1+t)
  for _ in range(10):
   dx=(x*(1+t*x**alpha)-z)/(1+(1+alpha)*t*x**alpha)
   x-=dx
  A=math.sqrt((1+eps*x**alpha)*(1+eps*r**(-alpha)*x**alpha))
  return -2*(math.log(x)*(A/(1+(1+alpha)*t*x**alpha)-1)-math.log1p(t*x**alpha))
 row=[]
 for K in [64,256,1024,4096,16384]:
  k=2*math.pi*c*K;Z=1+t
  baseline=4*K*(sici(k*Z)[0]-math.log(Z)*math.sin(k*Z))/k
  val=baseline+2*K*quad(residual,0,Z,weight='cos',wvar=k,epsabs=1e-13,limit=500,maxp1=150)[0]
  q=(val-1/c)*K**alpha/math.log(K)/expected
  row.append([K, q])
 if not (abs(row[-1][1]-1)<abs(row[0][1]-1) and .3<row[-1][1]<3):raise ValueError((alpha,row))
 out.append(dict(alpha=alpha,expected=expected,ratios=row))
print(json.dumps(out,indent=2))
