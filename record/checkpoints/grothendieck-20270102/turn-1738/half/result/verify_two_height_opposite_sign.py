import numpy as np,json
from scipy.integrate import quad_vec
b,c=5.,10.
out=[]
def fixture(k):
 def field(s,x):
  r=np.exp(-s/k); w=-np.expm1(-s/k); t=np.sin(x/2)**2
  D=w*w+4*r*t; num=-np.expm1(-2*s/k)
  P=num/D; dD=(2*w*r-4*r*t)/k
  dP=P*(2*r*r/(k*num)-dD/D)
  return P,dP,D,w,r
 def fun(y):
  x=y/np.sqrt(k)
  pb,db,Db,wb,rb=field(b,x);pc,dc,Dc,wc,rc=field(c,x)
  diff=(wb-wc)*(wb+wc)+4*(rb-rc)*np.sin(x/2)**2
  logF=min(0.,b-c+k*np.log1p(diff/Dc))
  F=np.exp(logF)
  # scaled integrand for 1-M and derivatives of M
  return np.array([-np.expm1(logF),F*pb,-F*pc,F*(pb*pb+db),F*(pc*pc-dc)])/np.pi
 val,err=quad_vec(fun,0,np.pi*np.sqrt(k),epsabs=1e-8,epsrel=1e-8,limit=400)
 Ward=(val[3]-val[4]+2*(1/b-2/(b+c)+2/(c-b))*val[1]-2*(1/c-2/(b+c)-2/(c-b))*val[2])/np.sqrt(k)
 return dict(k=k,scaled_defect=float(val[0]),scaled_ward=float(Ward*np.sqrt(k)),ward=float(Ward),quadrature_error=float(err))
for k in [1,41,41**2,41**3,41**4]:
 out.append(fixture(k))
q=c*c-b*b
assert out[0]['ward']>0 and out[-1]['ward']<0
lim_def=np.sqrt(q/np.pi);lim_ward=-3/np.sqrt(q*np.pi)
assert abs(out[-1]['scaled_defect']-lim_def)<.05 and abs(out[-1]['scaled_ward']-lim_ward)<.01
print(json.dumps(dict(b=b,c=c,limit_scaled_defect=lim_def,limit_scaled_ward=lim_ward,checks=out),indent=2))
