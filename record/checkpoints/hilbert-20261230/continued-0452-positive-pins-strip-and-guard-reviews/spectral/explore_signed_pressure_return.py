"""Exploratory only, not a certificate."""
from pathlib import Path
src=Path(__file__).with_name('explore_pressure_dual_2d.py').read_text()
if len(sysarg:=__import__('sys').argv)>1:src=src.replace('H=40;P=2','H='+sysarg[1]+';P=2')
exec(src.split('for t in [1.625')[0])
from scipy.optimize import brentq
i0=ind[QH,QH];mask=np.nonzero(np.arange(len(X))!=i0)[0];one=np.ones(len(mask))
for t in [1.62,1.66,1.7,1.74,1.76,1.78,1.8,1.82]:
 L=[]; lows=[]; lclose=[]
 for sgn in [1,-1]:
  f=np.fft.fft2(np.exp(sgn*t*G))/nq/np_
  ff=np.array([[f[k%nq,l%np_] for l in range(-P,P+1)] for k in range(-H,H+1)])
  err=float(np.abs(f).sum()-np.abs(ff).sum());ff[H,P]+=err
  M=csr_matrix((ff.ravel()[arr],(rows,cols)),shape=(len(X),)*2)
  D=M[mask][:,mask];b=M[i0,mask].toarray().ravel();c=M[mask,i0].toarray().ravel();a=M[i0,i0].real;d=abs(D).tocsr()
  u=one;rr=0
  for j in range(600):
   u=d@u;rr=max(u);u/=rr
  z=c.copy();alpha=[]
  for j in range(24):
    alpha.append(np.real(b@z));z=D@z
  cd=abs(c);r=rr*1.065;v=cd.copy()
  for j in range(500):v=cd+d@v/r
  dt=abs(b).copy()
  for j in range(24):dt=dt@d
  tail=lambda x:(dt@v)*x**-25
  def h(x):return x-a-sum(c0/x**(j+1) for j,c0 in enumerate(alpha))
  qq=brentq(h,max(rr+1e-8,1.1),3)
  uu=brentq(lambda x:x-a-sum(max(0,c0)/x**(j+1) for j,c0 in enumerate(alpha))-tail(x),max(r+1e-5,1.1),3)
  ll=brentq(lambda x:x-a-sum(min(0,c0)/x**(j+1) for j,c0 in enumerate(alpha))+tail(x),max(r+1e-5,1.1),3)
  L.append(uu);lows.append(ll);lclose.append(qq)
  print(t,sgn,'zblock/rho, bounds true abs',a,rr,ll,qq,uu,'tail',tail(qq),'s0..2',alpha[:3],flush=True)
 print(t,'upper/lower/center',*[(np.log(np.prod(x))+np.log(6)/2)/t for x in (L,lows,lclose)],flush=True)
