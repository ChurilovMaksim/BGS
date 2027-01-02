import numpy as np,json
rng=np.random.default_rng(814992)
out=[]
for n in [1,2,5,20,50]:
 for kind in ['clock','cluster','random']:
  a=2*np.pi*np.arange(n)/n if kind=='clock' else np.zeros(n) if kind=='cluster' else rng.uniform(0,2*np.pi,n)
  th=np.linspace(.00013,2*np.pi+.00013,32768,endpoint=False)
  b,c=.51,1.31
  B=lambda x: 1/np.tanh(x)
  A,Bc,Bb,Bcc=B((c-b)/(2*n)),B((b+c)/(2*n)),B(b/n),B(c/n)
  def rr(b,c):
   zb=np.exp(-b/n+1j*(th[:,None]+a)); zc=np.exp(-c/n+1j*(th[:,None]+a))
   rb=zb/(1-zb); rc=zc/(1-zc)
   F=np.exp(b-c+np.sum(2*(np.log(abs(1-zb))-np.log(abs(1-zc))),axis=1))
   return F,rb,rc
  F,rb,rc=rr(b,c)
  d=(rb-rc).mean(1); rcmean=rc.mean(1)
  W=2*F*(abs(d)**2+(d*(1+2*rcmean)).real+np.sum(abs(rb-rc)**2+((1+2*rc)*(rb-rc)).real,axis=1)/n**2)
  Pb=1+2*rb.mean(1).real; Pc=1+2*rcmean.real
  dbPb=-2*(rb*(1+rb)).mean(1).real/n; dcPc=-2*(rc*(1+rc)).mean(1).real/n
  rhs=np.mean(F*(Pb**2-Pc**2+dbPb+dcPc+2/n*((Bb-Bc+A)*Pb+(Bcc-Bc-A)*Pc)))
  error=abs(2*np.mean(W)-rhs)
  assert error<1e-8
  # finite difference PDE using actual determinant-ratio averages
  m=lambda b,c:rr(b,c)[0].mean()
  h=1e-4; M=F.mean()
  mbp,mbm=m(b+h,c),m(b-h,c); mcp,mcm=m(b,c+h),m(b,c-h)
  fd=(mbp+mbm-2*M-(mcp+mcm-2*M))/h**2+2/n*((Bb-Bc+A)*(mbp-mbm)/(2*h)-(Bcc-Bc-A)*(mcp-mcm)/(2*h))
  assert abs(fd-rhs)<2e-6
  out.append(dict(n=n,kind=kind,analytic_error=float(error),finite_difference_error=float(abs(fd-rhs)),ward=float(np.mean(W))))
print(json.dumps(out,indent=2))
