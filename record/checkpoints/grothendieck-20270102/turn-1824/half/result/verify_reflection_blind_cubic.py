import numpy as np,json
angles=np.array([0,np.pi/3,np.pi])
p=lambda n:np.exp(1j*n*angles).sum()/3
assert abs(p(-1)**2*p(2)+1j*np.sqrt(3)/27)<1e-14
out=[]
for s in [3.,6.,9.]:
 q=np.exp(-2*s/3)
 C=sum(q**(a+b)*p(-a)*p(-b)*p(a+b) for a in range(1,81) for b in range(1,81))
 expected=-np.sqrt(3)/27*q*q
 bound=q**3*(2-q)/(1-q)**2
 assert abs(C.imag-expected)<=bound+1e-15
 if s>=6: assert C.imag<0
 th=np.linspace(.000271,2*np.pi+.000271,32768,endpoint=False)
 fields=[]
 for a in [angles,-angles]:
  t=th if a is angles else -th
  z=np.exp(-s/3+1j*(t[:,None]-a))
  Z=1j*np.mean((1+z)/(1-z),axis=1)
  fields.append(Z)
 error=np.max(abs(fields[1]+fields[0].conj()))
 assert error<1e-14
 real=np.mean(fields[0].real*(abs(fields[0])**2+1))
 assert abs(real+8*C.imag)<1e-13
 out.append(dict(s=s,imag_cubic=float(C.imag),leading=float(expected),remainder_bound=float(bound),p2_real=float(real),reflection_error=float(error)))
print(json.dumps(out,indent=2))
