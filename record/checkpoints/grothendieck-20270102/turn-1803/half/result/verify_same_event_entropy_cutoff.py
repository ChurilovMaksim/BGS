import numpy as np,json
rng=np.random.default_rng(4118)
out=[]
for n in [1,3,41,128]:
 for kind in ['clock','cluster','random']:
  a=2*np.pi*np.arange(n)/n if kind=='clock' else np.zeros(n) if kind=='cluster' else rng.uniform(0,2*np.pi,n)
  x=np.linspace(.000271,2*np.pi+.000271,32768,endpoint=False)
  for s in [.37,1.3,3.0]:
   # Maintained upper cot: positive Fourier from p_-m e^{im alpha}
   z=np.exp(-s/n+1j*(x[:,None]-a))
   R=z/(1-z);Z=1j*(1+2*R.mean(1))
   dZ=-2j*(R*(1+R)).mean(1)/n
   X,Y=Z.real,Z.imag;dX,dY=dZ.real,dZ.imag
   # Direct conjugate anchor derivative quotient.
   Zprime=-2j*dZ
   direct=(Z*Z+1)*Z.conj()+1j*Zprime.conj()/s-(Z-Z.conj())/s**2
   realimag=X*(abs(Z)**2+1)-2*dX/s+1j*(Y*(abs(Z)**2-1-2/s**2)+2*dY/s)
   re=np.max(abs(direct-realimag))/max(1,np.max(abs(direct)))
   assert re<1e-12
   D=-np.mean(dY*np.log(Y));sup=2*np.exp(-2*s/n)/(n*(-np.expm1(-2*s/n)))
   assert D>=-1e-8 and D<=sup+1e-7
   order=np.argsort(Y); vals=Y[order]; A=np.cumsum(dY[order])/len(Y)
   minA=float(A.min()); integ=float(np.sum(A[:-1]*np.diff(np.log(vals))))
   assert minA>-1e-7 and abs(integ-D)<1e-7
   out.append(dict(n=n,kind=kind,s=s,residual_formula_rel=float(re),entropy_dissipation=float(D),single_kernel_bound=float(sup),integral_threshold_error=abs(integ-D),min_threshold_mass=minA))
print(json.dumps(out,indent=2))
